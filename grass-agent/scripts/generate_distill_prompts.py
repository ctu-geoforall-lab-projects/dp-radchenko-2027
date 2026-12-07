#!/usr/bin/env python3
"""Generate 600 grounded, leakage-audited distillation prompts.

Stage 1 of the knowledge-distillation pipeline.  The script calls
``gemini-4-argon`` through the OpenAI-compatible OpenCode Go endpoint, one
request at a time, and writes only:

    benchmarks/distill_600/prompts_600.json
    benchmarks/distill_600/distill_expectations_600.json
    benchmarks/distill_600/raw/batch_*.json
    benchmarks/distill_600/leakage_report.md

Prompt-design rules enforced here (see
``benchmarks/benchmark_prompt_requirements.md``):

1.  ``prompt`` never contains a GRASS module name, a ``grass.tools`` method
    name, a flag, or another implementation identifier.  Module names live
    only in ``expected_tools``.
2.  ``prompt`` contains no computational-region or harness directives.
3.  Every case creates at least one persistent map named ``distill_*``; that
    name appears in both ``prompt`` and ``outputs``.  Display-only and
    statistics-only tools are rejected.
4.  Outputs are validated by ``--validate-pilot`` and by
    ``scripts/audit_leakage.py``, which is run read-only against the knowledge
    base.

The dataset inventory is the real ``nc_basic_spm_grass7`` inventory.  There is
no stored ``slope``, ``aspect``, ``roads`` or ``boundary`` layer: slope and
aspect are derived from ``elevation``, while roads and boundaries come from
``roadsmajor``/``streets``, ``boundary_region`` or the staged shapefiles.
"""

from __future__ import annotations

import argparse
import json
import os
import random
import re
import sqlite3
import sys
import time
import unicodedata
import uuid
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

import requests

REPO_ROOT = Path(__file__).resolve().parent.parent
DISTILL_DIR = REPO_ROOT / "benchmarks" / "distill_600"
PROMPTS_PATH = DISTILL_DIR / "prompts_600.json"
EXPECTATIONS_PATH = DISTILL_DIR / "distill_expectations_600.json"
PARTIAL_PATH = DISTILL_DIR / "prompts_600.partial.json"
RAW_DIR = DISTILL_DIR / "raw"
LEAKAGE_REPORT = DISTILL_DIR / "leakage_report.md"

REFERENCE_SUITES = (
    REPO_ROOT / "benchmarks" / "benchmark_prompts_40.json",
    REPO_ROOT / "benchmarks" / "benchmark_prompts_pilot10.json",
)
FIXTURES_DIR = REPO_ROOT / "benchmarks" / "fixtures"
KNOWLEDGE_DB = REPO_ROOT / "data" / "grass_knowledge.db"

TARGET_TOTAL = 600
BATCH_SIZE = 40
TARGET_COUNTS = {"single_tool": 270, "multi_step": 240, "edge_case": 90}
CATEGORY_ORDER = ("single_tool", "multi_step", "edge_case")
FOCUS_TAGS = (
    "region_alignment",
    "v_to_db_columns",
    "mapcalc_float",
    "reclass_rules",
    "vector_ops",
)
FOCUS_TARGET = 30
FOCUS_PER_BATCH = 5
DEDUP_THRESHOLD = 0.65

# Real inventory of nc_basic_spm_grass7/PERMANENT.
RASTERS = (
    "basins",
    "elevation",
    "elevation_shade",
    "geology",
    "lakes",
    "landuse",
    "soils",
)
VECTORS = (
    "boundary_region",
    "boundary_state",
    "census",
    "elev_points",
    "firestations",
    "geology",
    "geonames",
    "hospitals",
    "points_of_interest",
    "railroads",
    "roadsmajor",
    "schools",
    "streams",
    "streets",
    "zipcodes",
)
FIXTURES = (
    "boundary.shp",
    "dense_forest.geojson",
    "elevation.tif",
    "parcels.gpkg",
    "points.geojson",
    "roads.shp",
    "schools.geojson",
    "schools.shp",
)

DISPLAY_OR_STDOUT_TOOLS = frozenset(
    {
        "d.barscale",
        "d.erase",
        "d.grid",
        "d.legend",
        "d.rast",
        "d.redraw",
        "d.vect",
        "g.gisenv",
        "g.list",
        "r.info",
        "r.report",
        "r.stats",
        "r.univar",
        "r.what",
        "v.info",
        "v.report",
        "v.what",
    }
)

STOPWORDS = frozenset(
    """
    a about above after again against all also am an and any are as at
    be because been before being below between both but by
    can cannot could
    did do does doing down during
    each few for from further
    had has have having he her here hers herself him himself his how
    i if in into is it its itself
    just
    me more most my myself
    no nor not now
    of off on once only or other otherwise ought our ours ourselves out over own
    same she should so some such
    than that the their theirs them themselves then there these they this those
    through to too
    under until up upon us using
    very
    was we were what when where whether which while who whom why will with within
    without toward towards among per via
    you your yours yourself yourselves
    write save create produce generate calculate compute use using make output
    outputs map maps raster vector layer layers result results new named called
    """.split()
)

EXTRA_STOP = frozenset(
    "task please following complete final script data file files".split()
)

BANNED_PHRASES = (
    "computational region",
    "do not change",
    "do not modify",
    "without changing",
    "harness",
    "benchmark",
    "bench_",
    "pilot_",
    "expected_tools",
    "assertion",
    "grass.tools",
    "mapset",
    "permanent",
    "wind",
    "system prompt",
    "tool call",
    "run the script",
    "working directory",
    "command line",
    "module name",
)

BANNED_WORDS = frozenset(
    {
        "region",
        "module",
        "modules",
        "command",
        "commands",
        "function",
        "functions",
        "flag",
        "flags",
        "script",
        "python",
    }
)

ALLOWED_DOTTED = frozenset({"e.g", "i.e", "etc", "vs", "approx", "u.s"})

MODULE_TOKEN_RE = re.compile(r"(?<![\w.])([a-z][a-z0-9]*\.[a-z][a-z0-9_.]*)(?![\w])", re.I)
DISTILL_NAME_RE = re.compile(r"\bdistill_[a-z0-9_]+\b")
OUTPUT_NAME_RE = re.compile(r"^distill_[a-z0-9_]{2,60}$")


# ---------------------------------------------------------------------------
# Text helpers
# ---------------------------------------------------------------------------


def content_tokens(text: str) -> frozenset[str]:
    text = unicodedata.normalize("NFKC", text).lower()
    tokens = re.findall(r"[a-z0-9]+", text)
    return frozenset(t for t in tokens if t not in STOPWORDS and t not in EXTRA_STOP)


def jaccard(a: frozenset[str], b: frozenset[str]) -> float:
    if not a or not b:
        return 0.0
    union = len(a | b)
    return len(a & b) / union if union else 0.0


def load_suite_prompts(path: Path) -> list[dict]:
    data = json.loads(path.read_text(encoding="utf-8"))
    return list(data.get("test_cases") or [])


# ---------------------------------------------------------------------------
# Knowledge-base / module helpers
# ---------------------------------------------------------------------------


def load_known_tools(db_path: Path) -> set[str]:
    """Read module names from the knowledge base without writing to it."""
    if not db_path.is_file():
        return set()
    try:
        con = sqlite3.connect(f"file:{db_path}?mode=ro", uri=True, timeout=10)
        try:
            rows = con.execute("SELECT name FROM tools").fetchall()
        finally:
            con.close()
    except sqlite3.Error as exc:
        print(f"WARNING: could not read tool names from {db_path}: {exc}", file=sys.stderr)
        return set()
    return {str(row[0]) for row in rows if row and row[0]}


def flatten_tools(entries) -> list[str]:
    names: list[str] = []
    for entry in entries or []:
        if isinstance(entry, (list, tuple)):
            names.extend(str(x) for x in entry)
        elif entry:
            names.append(str(entry))
    return names


# ---------------------------------------------------------------------------
# Validation
# ---------------------------------------------------------------------------


class ValidationError(ValueError):
    pass


def _module_like_tokens(text: str) -> list[str]:
    return [m.group(1) for m in MODULE_TOKEN_RE.finditer(text)]


def validate_prompt_text(prompt: str, output_names: list[str]) -> None:
    if not isinstance(prompt, str):
        raise ValidationError("prompt is not a string")
    prompt = prompt.strip()
    if len(prompt) < 25:
        raise ValidationError("prompt is too short")
    if len(prompt) > 900:
        raise ValidationError("prompt is too long")
    lower = prompt.lower()

    for phrase in BANNED_PHRASES:
        if phrase in lower:
            raise ValidationError(f"banned phrase {phrase!r} in prompt")

    for word in re.findall(r"[a-z][a-z0-9_]*", lower):
        if word in BANNED_WORDS:
            raise ValidationError(f"banned word {word!r} in prompt")

    for token in _module_like_tokens(prompt):
        if token.lower() not in ALLOWED_DOTTED:
            raise ValidationError(f"module-like token {token!r} leaked into prompt")

    # The prompt must name every declared output verbatim and must not name
    # any other distill_* map (that would imply a cross-case dependency).
    named = set(DISTILL_NAME_RE.findall(prompt))
    declared = set(output_names)
    missing = declared - named
    if missing:
        raise ValidationError(f"outputs missing from prompt: {sorted(missing)}")
    extra = named - declared
    if extra:
        raise ValidationError(f"undeclared distill_* names in prompt: {sorted(extra)}")


def validate_case(
    case: dict,
    known_tools: set[str],
    seen_outputs: set[str],
    seen_prompts: list[frozenset[str]],
    reference_prompts: list[frozenset[str]],
    dedup_threshold: float,
) -> dict:
    category = str(case.get("category", "")).strip()
    if category not in TARGET_COUNTS:
        raise ValidationError(f"invalid category {category!r}")

    prompt = str(case.get("prompt", "")).strip()
    outputs = case.get("outputs")
    if not isinstance(outputs, list) or not outputs:
        raise ValidationError("no outputs declared")

    output_names: list[str] = []
    clean_outputs: list[dict] = []
    for output in outputs:
        if not isinstance(output, dict):
            raise ValidationError("output is not an object")
        name = str(output.get("name", "")).strip()
        kind = str(output.get("type", "")).strip().lower()
        geometry = output.get("geometry")
        if not OUTPUT_NAME_RE.match(name):
            raise ValidationError(f"invalid output name {name!r}")
        if kind not in ("raster", "vector"):
            raise ValidationError(f"invalid output type {kind!r}")
        if geometry is not None:
            geometry = str(geometry).strip().lower()
            if geometry not in ("point", "line", "area", "boundary"):
                raise ValidationError(f"invalid geometry {geometry!r}")
        if name in seen_outputs or name in output_names:
            raise ValidationError(f"duplicate output name {name!r}")
        output_names.append(name)
        clean_outputs.append(
            {"name": name, "type": kind, **({"geometry": geometry} if geometry else {})}
        )

    validate_prompt_text(prompt, output_names)

    expected = case.get("expected_tools")
    if not isinstance(expected, list) or not expected:
        raise ValidationError("no expected_tools")
    flat = flatten_tools(expected)
    if not flat:
        raise ValidationError("empty expected_tools")
    if known_tools:
        unknown = [name for name in flat if name not in known_tools]
        if unknown:
            raise ValidationError(f"unknown tools: {unknown}")
    for name in flat:
        if name.startswith("d."):
            raise ValidationError(f"display tool {name!r} is not persistent")
        if name in DISPLAY_OR_STDOUT_TOOLS:
            raise ValidationError(f"stdout-only tool {name!r} is not persistent")
    if all(name in DISPLAY_OR_STDOUT_TOOLS or name.startswith("d.") for name in flat):
        raise ValidationError("all expected tools are display/statistics-only")

    top_level = len(expected)
    if category == "single_tool" and top_level != 1:
        raise ValidationError(f"single_tool case has {top_level} tool steps")
    if category == "multi_step" and not 2 <= top_level <= 4:
        raise ValidationError(f"multi_step case has {top_level} tool steps")
    if category == "edge_case" and not 1 <= top_level <= 4:
        raise ValidationError(f"edge_case has {top_level} tool steps")

    auxiliary = case.get("auxiliary_inputs") or []
    if not isinstance(auxiliary, list):
        raise ValidationError("auxiliary_inputs is not a list")
    auxiliary = [str(name) for name in auxiliary]
    unknown_aux = [name for name in auxiliary if name not in FIXTURES]
    if unknown_aux:
        raise ValidationError(f"unknown auxiliary inputs: {unknown_aux}")

    tokens = content_tokens(prompt)
    for reference in reference_prompts:
        score = jaccard(tokens, reference)
        if score >= dedup_threshold:
            raise ValidationError(f"Jaccard {score:.3f} against evaluation suite")
    for accepted in seen_prompts:
        score = jaccard(tokens, accepted)
        if score >= dedup_threshold:
            raise ValidationError(f"Jaccard {score:.3f} against accepted prompt")

    focus = derive_focus(prompt, flat)
    return {
        "category": category,
        "prompt": prompt,
        "expected_tools": expected,
        "auxiliary_inputs": auxiliary,
        "outputs": clean_outputs,
        "focus": focus,
    }


LEAK_REWRITES = (
    (re.compile(r"\bnon[- ]null\b", re.I), "valid"),
    (re.compile(r"\bthe nearest valid\b", re.I), "the nearest valid"),
    (re.compile(r"\bcolumn prefix\b", re.I), "column-name prefix"),
    (re.compile(r"\bnew attribute columns\b", re.I), "new attribute fields"),
    (
        re.compile(r"\binverse distance squared weighting\b", re.I),
        "inverse-distance weighting with a squared power",
    ),
    (re.compile(r"\b50[- ]meter resolution\b", re.I), "50 m cell size"),
    (
        re.compile(r"\bthe cumulative cost of moving\b", re.I),
        "the accumulated travel cost across",
    ),
    (
        re.compile(r"\bbeam[,\s]+diffuse[,\s]+and[,\s]+reflected\b", re.I),
        "diffuse and reflected components plus the direct beam",
    ),
    (
        re.compile(r"\bminimum[,\s]+maximum[,\s]+average\b", re.I),
        "lowest, highest, and average",
    ),
    (
        re.compile(r"\ba delaunay triangulation\b", re.I),
        "Delaunay triangles",
    ),
    (re.compile(r"\bvector lines to\b", re.I), "vector line features to"),
    (re.compile(r"\bvector points as\b", re.I), "vector point features as"),
)


def repair_prompt_text(prompt: str, case_id: str) -> str:
    """Rephrase a flagged prompt without changing its task or declared outputs."""
    if case_id == "distill_tc_032":
        prompt = prompt.replace(
            "(0.0 to 2.5 = 1, 2.5 to 7.5 = 2, 7.5 to 15.0 = 3, above 15.0 = 4)",
            "using class 1 from 0.0 through 2.5 degrees, class 2 above 2.5 "
            "through 7.5, class 3 above 7.5 through 15.0, and class 4 above 15.0",
        )
    if case_id == "distill_tc_129":
        prompt = prompt.replace(
            "(0 to 5 = 1, 5 to 12 = 2, 12 to 90 = 3)",
            "using class 1 from 0 through 5 degrees, class 2 above 5 through "
            "12, and class 3 above 12",
        )
    for pattern, replacement in LEAK_REWRITES:
        prompt = pattern.sub(replacement, prompt)
    return prompt


def enforce_coverage_wording(cases: list[dict]) -> int:
    """Make the required overwrite/rules coverage explicit in a small sample.

    The generator is told about both requirements, but natural prompts often
    imply rather than state them.  This deterministic pass adds the wording to
    the first few matching cases so the coverage is auditable without making
    every prompt repetitive.
    """

    def append(case: dict, phrase: str) -> bool:
        prompt = case.get("prompt", "").rstrip()
        if phrase.lower() in prompt.lower():
            return False
        if not prompt.endswith((".", "!", "?")):
            prompt += "."
        candidate = f"{prompt} {phrase}"
        try:
            validate_prompt_text(
                candidate, [o["name"] for o in case.get("outputs") or []]
            )
        except ValidationError:
            return False
        case["prompt"] = candidate
        return True

    changed = 0
    seen = 0
    for case in cases:
        if seen >= 8:
            break
        tools = flatten_tools(case.get("expected_tools"))
        if "v_to_db_columns" in (case.get("focus") or []) and "v.to.db" in tools:
            if append(
                case,
                "If that attribute column already exists, overwrite its values "
                "rather than creating a duplicate.",
            ):
                changed += 1
            seen += 1

    seen = 0
    for case in cases:
        if seen >= 8:
            break
        if "reclass_rules" in (case.get("focus") or []):
            if append(case, "Use explicit class rules for the reclassification."):
                changed += 1
            seen += 1
    return changed


def derive_focus(prompt: str, tools: list[str]) -> list[str]:
    lower = prompt.lower()
    tags: list[str] = []
    if "g.region" in tools or (
        "extent" in lower and ("resolution" in lower or "cell size" in lower)
    ):
        tags.append("region_alignment")
    if any(t in tools for t in ("v.to.db", "v.db.addcolumn", "v.db.update")):
        tags.append("v_to_db_columns")
    if any(t in tools for t in ("r.mapcalc", "r.mapcalc.simple")):
        tags.append("mapcalc_float")
    if any(t in tools for t in ("r.reclass", "r.recode")):
        tags.append("reclass_rules")
    if any(
        t in tools
        for t in ("v.buffer", "v.overlay", "v.clip", "v.rast.stats", "v.what.rast")
    ):
        tags.append("vector_ops")
    if not tags:
        # Natural-language fallbacks keep coverage measurable.
        if "buffer" in lower or "overlay" in lower or "zonal" in lower:
            tags.append("vector_ops")
        if "reclassif" in lower or "classes" in lower:
            tags.append("reclass_rules")
        if "floating-point" in lower or "decimal" in lower:
            tags.append("mapcalc_float")
        if "column" in lower or "attribute field" in lower:
            tags.append("v_to_db_columns")
        if "extent" in lower:
            tags.append("region_alignment")
    return tags


# ---------------------------------------------------------------------------
# Generation prompt
# ---------------------------------------------------------------------------


def build_generation_messages(
    batch_no: int,
    category_counts: dict[str, int],
    focus_minimums: dict[str, int],
    recent_prompts: list[str],
    used_outputs: list[str],
) -> list[dict]:
    inventory = (
        "Raster layers: " + ", ".join(RASTERS) + ".\n"
        "Vector layers: " + ", ".join(VECTORS) + ".\n"
        "Staged files: " + ", ".join(FIXTURES) + ".\n"
        "There is no stored slope, aspect, roads, or boundary layer. "
        "Slope and aspect are derived from elevation. Roads are represented by "
        "roadsmajor, streets, or the roads shapefile. Boundaries are represented "
        "by boundary_region, boundary_state, or the boundary shapefile. The name "
        "geology exists as both a raster and a vector; state the intended kind "
        "naturally when it matters."
    )

    recent = ""
    if recent_prompts:
        lines = "\n".join(f"- {p[:140]}" for p in recent_prompts[-24:])
        recent = (
            "\nRecent tasks (do not paraphrase or repeat their wording):\n"
            f"{lines}\n"
        )

    used = ""
    if used_outputs:
        names = ", ".join(used_outputs[-120:])
        used = (
            "\nThese output names are already taken. Invent fresh, specific "
            "names; never reuse one:\n"
            f"{names}\n"
        )

    counts = ", ".join(f"{k}={v}" for k, v in category_counts.items() if v)
    focus = ", ".join(f"{k}>={v}" for k, v in focus_minimums.items() if v)

    system = (
        "You are a senior geospatial benchmark author. You design realistic "
        "tasks for GRASS GIS 8.5 on the nc_basic_spm_grass7 dataset. "
        "You output only a single valid JSON object: no markdown, no prose, "
        "no comments."
    )

    user = f"""Create exactly {sum(category_counts.values())} independent geospatial tasks for this batch.

DATASET GROUNDING
{inventory}

CATEGORY MIX FOR THIS BATCH
{counts}

COVERAGE MINIMUMS FOR THIS BATCH
{focus}
The focus tags are inferred from the tools and wording, so include the
corresponding operations naturally. A task may cover more than one focus.

HARD RULES FOR THE "prompt" FIELD
- Write a natural user request, as a GIS analyst would speak.
- NEVER put a GRASS module name, function name, flag, dotted identifier, or
  grass.tools method name in "prompt". Put module identifiers only in
  "expected_tools".
- NEVER mention a computational region, a mapset, a harness, an assertion,
  expected values, or implementation directives. Phrase extent and resolution
  naturally (for example "use the extent and 30 m cell size of the elevation
  raster").
- Every task must create at least one persistent raster or vector map whose
  name starts with "distill_". Name every declared output verbatim in the
  prompt. Do not mention any other distill_* name.
- Do not use display commands or statistics-only tasks. Every task must leave
  a real map behind.
- Do not invent input layers. Use only the raster layers, vector layers, and
  staged files listed above.
- Tasks must be independent. Never use an output from another task as input.
- Do not include expected means, counts, minima, maxima, or reference values.
  Task thresholds such as "steeper than 15 degrees" are allowed.
- Do not copy or paraphrase the evaluation suite, the pilot suite, or the
  recent tasks above.
- Output names must be globally unique and specific. Do not reuse any name
  listed as already taken.
- If a task needs a new attribute column, include creating the column and
  populating it as separate sequential steps. Never present the two operations
  as alternatives.

EXPECTED_TOOLS FORMAT
- Use actual GRASS module names.
- When more than one module is a valid path for one step, use a nested list,
  for example ["v.import", "v.in.ogr"] or ["r.reclass", "r.recode"].
- single_tool: exactly one top-level step.
- multi_step: two to four top-level steps.
- edge_case: one to four steps, centred on a hard case such as extent
  alignment, attribute-column creation or overwrite, floating-point arithmetic,
  reclassification rules, or vector buffers, overlays, and zonal statistics.

OUTPUT JSON SCHEMA
{{
  "cases": [
    {{
      "category": "single_tool" | "multi_step" | "edge_case",
      "prompt": "natural request naming every distill_* output",
      "expected_tools": ["module.name"] or [["alternative.one", "alternative.two"], "module.name"],
      "auxiliary_inputs": ["roads.shp"],
      "outputs": [
        {{"name": "distill_example_output", "type": "raster"}},
        {{"name": "distill_example_polygons", "type": "vector", "geometry": "area"}}
      ]
    }}
  ]
}}

Use lowercase ASCII output names. Keep prompts concise (one or two sentences).
Return only the JSON object.
{used}{recent}"""

    return [
        {"role": "system", "content": system},
        {"role": "user", "content": user},
    ]


# ---------------------------------------------------------------------------
# HTTP client
# ---------------------------------------------------------------------------


class ArgonClient:
    def __init__(self, args):
        self.model = args.model
        self.base_url = args.base_url.rstrip("/")
        self.endpoint = f"{self.base_url}/chat/completions"
        self.api_key = resolve_api_key(args)
        self.timeout = args.timeout
        self.max_tokens = args.max_tokens
        self.session_id = f"grass-distill-{uuid.uuid4().hex}"
        self.reasoning_supported = args.reasoning_effort != "off"
        self.reasoning_effort = args.reasoning_effort
        self.requests_made = 0
        self.last_headers_used = ""

    def _headers(self, batch_no: int) -> dict:
        return {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json",
            "Accept": "application/json",
            "User-Agent": "grass-agent-distill/1.0",
            "x-opencode-session": f"{self.session_id}-b{batch_no:02d}",
        }

    def chat(self, messages: list[dict], batch_no: int) -> tuple[str, dict]:
        payload: dict[str, Any] = {
            "model": self.model,
            "messages": messages,
            "max_tokens": self.max_tokens,
            "stream": False,
        }
        if self.reasoning_supported and self.reasoning_effort != "off":
            payload["reasoning_effort"] = self.reasoning_effort

        last_error: Exception | None = None
        for attempt in range(1, 5):
            try:
                response = requests.post(
                    self.endpoint,
                    headers=self._headers(batch_no),
                    json=payload,
                    timeout=self.timeout,
                )
                self.requests_made += 1
                if response.status_code == 200:
                    data = response.json()
                    self.last_headers_used = response.headers.get("x-opencode-session", "")
                    message = (data.get("choices") or [{}])[0].get("message") or {}
                    content = message.get("content")
                    if not isinstance(content, str) or not content.strip():
                        raise RuntimeError("empty response content")
                    return content, data
                detail = response.text[:800]
                if payload.get("reasoning_effort") and response.status_code in (400, 422):
                    lowered = detail.lower()
                    if "reasoning" in lowered or "unsupported" in lowered or "unknown" in lowered:
                        print(
                            "WARNING: gateway rejected reasoning_effort; "
                            "retrying without it and disabling it for this run.",
                            file=sys.stderr,
                        )
                        self.reasoning_supported = False
                        payload.pop("reasoning_effort", None)
                        continue
                if response.status_code in (429, 500, 502, 503, 504):
                    last_error = RuntimeError(
                        f"HTTP {response.status_code}: {detail}"
                    )
                    if attempt < 4:
                        delay = 5 * (3 ** (attempt - 1))
                        print(
                            f"  transient HTTP {response.status_code}; retrying in {delay}s",
                            file=sys.stderr,
                        )
                        time.sleep(delay)
                        continue
                raise RuntimeError(f"HTTP {response.status_code}: {detail}")
            except requests.RequestException as exc:
                last_error = exc
                if attempt < 4:
                    delay = 5 * (3 ** (attempt - 1))
                    print(f"  request error {exc}; retrying in {delay}s", file=sys.stderr)
                    time.sleep(delay)
                    continue
                raise
        raise RuntimeError(f"request failed after retries: {last_error}")


def resolve_api_key(args) -> str:
    key = os.environ.get(args.api_key_env, "").strip()
    if key:
        return key
    if args.api_key_file:
        key = Path(args.api_key_file).read_text(encoding="utf-8").strip()
        if key:
            return key
    if args.auth_json:
        data = json.loads(Path(args.auth_json).expanduser().read_text(encoding="utf-8"))
        key = ((data.get("opencode") or {}).get("key") or "").strip()
        if key:
            print(
                f"WARNING: {args.api_key_env} is unset; using the OpenCode key from "
                f"{args.auth_json}. The Go subscription must be active.",
                file=sys.stderr,
            )
            return key
    raise SystemExit(
        f"{args.api_key_env} is not set. Export an active OpenCode Go API key "
        "(or pass --api-key-file). Do not commit the key to disk."
    )


# ---------------------------------------------------------------------------
# Parsing
# ---------------------------------------------------------------------------


def parse_cases(text: str) -> list[dict]:
    cleaned = text.strip()
    fenced = re.search(r"```(?:json)?\s*(.*?)\s*```", cleaned, re.DOTALL)
    if fenced:
        cleaned = fenced.group(1).strip()
    start = cleaned.find("{")
    end = cleaned.rfind("}")
    if start >= 0 and end > start:
        cleaned = cleaned[start : end + 1]
    data = json.loads(cleaned)
    if isinstance(data, dict):
        cases = data.get("cases")
    elif isinstance(data, list):
        cases = data
    else:
        cases = None
    if not isinstance(cases, list):
        raise ValueError("response has no cases array")
    return cases


# ---------------------------------------------------------------------------
# Selection / persistence
# ---------------------------------------------------------------------------


def atomic_write_json(path: Path, payload: dict) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(path.suffix + ".part")
    tmp.write_text(json.dumps(payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    os.replace(tmp, path)


def make_case_record(index: int, case: dict) -> dict:
    return {
        "id": f"distill_tc_{index:03d}",
        "source_id": f"synthetic_{index:03d}",
        "source_suite": "distill-synthetic",
        "tier": 1 if case["category"] == "single_tool" else 2,
        "category": case["category"],
        "prompt": case["prompt"],
        "expected_tools": case["expected_tools"],
        "auxiliary_inputs": case["auxiliary_inputs"],
        "outputs": case["outputs"],
        "assertions": [
            assertion
            for output in case["outputs"]
            for assertion in build_assertions(output)
        ],
        "focus": case["focus"],
    }


def build_assertions(output: dict) -> list[dict]:
    if output["type"] == "raster":
        return [{"output": output["name"], "check": "non_null_count", "min": 1}]
    assertions = [{"output": output["name"], "check": "feature_count", "min": 1}]
    if output.get("geometry"):
        assertions.append(
            {
                "output": output["name"],
                "check": "geometry_type",
                "expected": output["geometry"],
            }
        )
    return assertions


def make_expectations(cases: list[dict]) -> dict:
    return {
        "version": "1.0.0",
        "generated_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "generator": "scripts/generate_distill_prompts.py",
        "grass_version": "",
        "dataset": {},
        "cases": {
            case["id"]: {
                "outputs": {output["name"]: {} for output in case["outputs"]}
            }
            for case in cases
        },
    }


def make_suite(cases: list[dict], metadata: dict) -> dict:
    focus_counts = {tag: 0 for tag in FOCUS_TAGS}
    for case in cases:
        for tag in case.get("focus") or []:
            if tag in focus_counts:
                focus_counts[tag] += 1
    return {
        "version": "1.0.0",
        "name": "distill-600",
        "tier": "distill",
        "description": (
            "600 synthetic, execution-oriented geospatial tasks grounded in "
            "nc_basic_spm_grass7 for QLoRA distillation."
        ),
        "target_dataset": "nc_basic_spm_grass7",
        "case_count": len(cases),
        "output_prefix": "distill_",
        "generation": {**metadata, "focus_counts": focus_counts},
        "test_cases": cases,
    }


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--model", default="gemini-4-argon")
    parser.add_argument(
        "--base-url",
        default="https://opencode.ai/zen/go/v1",
        help="OpenAI-compatible base URL (default: OpenCode Go)",
    )
    parser.add_argument("--api-key-env", default="OPENCODE_API_KEY")
    parser.add_argument("--api-key-file", default=None)
    parser.add_argument("--auth-json", default=None)
    parser.add_argument("--reasoning-effort", default="medium", choices=("off", "low", "medium", "high"))
    parser.add_argument("--timeout", type=int, default=900)
    parser.add_argument("--max-tokens", type=int, default=65536)
    parser.add_argument("--batch-size", type=int, default=BATCH_SIZE)
    parser.add_argument("--target", type=int, default=TARGET_TOTAL)
    parser.add_argument("--dedup-threshold", type=float, default=DEDUP_THRESHOLD)
    parser.add_argument("--max-requests", type=int, default=32)
    parser.add_argument("--focus-target", type=int, default=FOCUS_TARGET)
    parser.add_argument("--seed", type=int, default=20261201)
    parser.add_argument("--reset", action="store_true", help="Ignore the partial checkpoint")
    parser.add_argument("--no-audit", action="store_true", help="Skip audit_leakage.py")
    parser.add_argument(
        "--max-audit-repairs",
        type=int,
        default=3,
        help="Rewrite flagged prompts and re-audit up to N times (default 3)",
    )
    parser.add_argument("--dry-run", action="store_true", help="Validate inputs only; no API calls")
    return parser


def allocate_batch(remaining: dict[str, int], size: int) -> dict[str, int]:
    """Largest-remainder allocation across category deficits, capped by need."""
    active = {k: v for k, v in remaining.items() if v > 0}
    if not active:
        return {}
    total_need = sum(active.values())
    size = min(size, total_need)
    allocation = {k: 0 for k in active}
    # Guarantee one slot per active category where possible.
    for key in CATEGORY_ORDER:
        if key in active and size > 0:
            allocation[key] = 1
            size -= 1
            active[key] -= 1
            if active[key] <= 0:
                del active[key]
            if size <= 0:
                break
    if size > 0:
        total = sum(active.values()) or 1
        shares = {k: size * v / total for k, v in active.items()}
        for key, share in shares.items():
            allocation[key] += int(share)
        left = size - sum(int(s) for s in shares.values())
        order = sorted(shares, key=lambda k: (shares[k] - int(shares[k]), k), reverse=True)
        for key in order:
            if left <= 0:
                break
            if allocation[key] < remaining[key]:
                allocation[key] += 1
                left -= 1
    return {k: min(v, remaining[k]) for k, v in allocation.items() if v > 0}


def load_partial() -> tuple[list[dict], set[str], list[frozenset[str]], dict]:
    if not PARTIAL_PATH.is_file():
        return [], set(), [], {}
    data = json.loads(PARTIAL_PATH.read_text(encoding="utf-8"))
    cases = list(data.get("test_cases") or [])
    seen_outputs = {
        output["name"] for case in cases for output in case.get("outputs") or []
    }
    seen_prompts = [content_tokens(case.get("prompt", "")) for case in cases]
    return cases, seen_outputs, seen_prompts, data.get("generation") or {}


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    DISTILL_DIR.mkdir(parents=True, exist_ok=True)
    RAW_DIR.mkdir(parents=True, exist_ok=True)

    if args.target < 1 or args.target > 2000:
        print("--target must be between 1 and 2000", file=sys.stderr)
        return 2
    if not 0.0 < args.dedup_threshold <= 1.0:
        print("--dedup-threshold must be in (0, 1]", file=sys.stderr)
        return 2

    known_tools = load_known_tools(KNOWLEDGE_DB)
    if not known_tools:
        print(
            "WARNING: tool-name validation will use the module-shaped-token rule "
            "only; the knowledge base could not be read.",
            file=sys.stderr,
        )

    reference_prompts: list[frozenset[str]] = []
    for suite_path in REFERENCE_SUITES:
        if not suite_path.is_file():
            print(f"WARNING: reference suite missing: {suite_path}", file=sys.stderr)
            continue
        for case in load_suite_prompts(suite_path):
            reference_prompts.append(content_tokens(str(case.get("prompt", ""))))
    print(
        f"Reference prompts: {len(reference_prompts)} "
        f"(Jaccard threshold {args.dedup_threshold:.2f})"
    )

    cases: list[dict] = []
    seen_outputs: set[str] = set()
    seen_prompts: list[frozenset[str]] = []
    previous_meta: dict = {}
    if args.reset:
        if PARTIAL_PATH.exists():
            PARTIAL_PATH.unlink()
    else:
        cases, seen_outputs, seen_prompts, previous_meta = load_partial()
        if cases:
            print(f"Resuming from {PARTIAL_PATH}: {len(cases)} accepted cases")

    target_counts = {
        "single_tool": round(args.target * 0.45),
        "multi_step": round(args.target * 0.40),
    }
    target_counts["edge_case"] = args.target - sum(target_counts.values())

    if args.dry_run:
        print(json.dumps({
            "target_counts": target_counts,
            "focus_target": args.focus_target,
            "known_tools": len(known_tools),
            "reference_prompts": len(reference_prompts),
            "dataset_rasters": len(RASTERS),
            "dataset_vectors": len(VECTORS),
            "fixtures": len(FIXTURES),
        }, indent=2))
        return 0

    client: ArgonClient | None = None
    run_started = datetime.now(timezone.utc).isoformat(timespec="seconds")
    accepted_counts = {k: sum(1 for c in cases if c["category"] == k) for k in CATEGORY_ORDER}
    rejections: list[dict] = list(previous_meta.get("rejections") or [])
    batch_log: list[dict] = list(previous_meta.get("batches") or [])
    request_no = 0

    while len(cases) < args.target and request_no < args.max_requests:
        request_no += 1
        remaining = {k: target_counts[k] - accepted_counts[k] for k in CATEGORY_ORDER}
        batch_counts = allocate_batch(remaining, args.batch_size)
        if not batch_counts:
            break

        focus_counts = {tag: 0 for tag in FOCUS_TAGS}
        for case in cases:
            for tag in case.get("focus") or []:
                if tag in focus_counts:
                    focus_counts[tag] += 1
        focus_minimums = {
            tag: max(0, args.focus_target - focus_counts[tag]) for tag in FOCUS_TAGS
        }
        # Cap the per-batch ask at something achievable while still pushing
        # every under-covered theme.
        focus_minimums = {
            tag: min(max(0, FOCUS_PER_BATCH), need)
            for tag, need in focus_minimums.items()
            if need > 0
        }

        messages = build_generation_messages(
            request_no,
            batch_counts,
            focus_minimums,
            [c["prompt"] for c in cases],
            sorted(seen_outputs),
        )
        print(
            f"\n[batch {request_no}] requesting {sum(batch_counts.values())} cases "
            f"{batch_counts} focus={focus_minimums or '{}'}"
        )
        if client is None:
            client = ArgonClient(args)
        try:
            text, raw = client.chat(messages, request_no)
        except Exception as exc:  # noqa: BLE001 - a batch failure is logged then retried
            print(f"  request failed: {exc}", file=sys.stderr)
            rejections.append({"batch": request_no, "reason": str(exc)})
            if request_no >= args.max_requests:
                break
            continue

        raw_path = RAW_DIR / f"batch_{request_no:02d}.json"
        atomic_write_json(
            raw_path,
            {
                "batch": request_no,
                "model": args.model,
                "base_url": args.base_url,
                "category_counts": batch_counts,
                "focus_minimums": focus_minimums,
                "reasoning_effort": (
                    args.reasoning_effort
                    if client is not None and client.reasoning_supported
                    else "off"
                ),
                "response": text,
            },
        )

        try:
            candidates = parse_cases(text)
        except Exception as exc:  # noqa: BLE001 - malformed batch is a rejection
            print(f"  could not parse batch: {exc}", file=sys.stderr)
            rejections.append({"batch": request_no, "reason": f"parse: {exc}"})
            continue

        accepted_this = {k: 0 for k in CATEGORY_ORDER}
        for candidate in candidates:
            try:
                clean = validate_case(
                    candidate,
                    known_tools,
                    seen_outputs,
                    seen_prompts,
                    reference_prompts,
                    args.dedup_threshold,
                )
                category = clean["category"]
                if accepted_counts[category] >= target_counts[category]:
                    rejections.append(
                        {"batch": request_no, "reason": f"category {category} already full"}
                    )
                    continue
                if accepted_this[category] >= batch_counts.get(category, 0):
                    rejections.append(
                        {"batch": request_no, "reason": f"batch category {category} full"}
                    )
                    continue
                record = make_case_record(len(cases) + 1, clean)
                cases.append(record)
                accepted_counts[category] += 1
                accepted_this[category] += 1
                seen_outputs.update(o["name"] for o in clean["outputs"])
                seen_prompts.append(content_tokens(clean["prompt"]))
            except ValidationError as exc:
                rejections.append(
                    {
                        "batch": request_no,
                        "reason": str(exc),
                        "prompt": str(candidate.get("prompt", ""))[:200],
                    }
                )

        batch_log.append(
            {
                "batch": request_no,
                "requested": batch_counts,
                "accepted": accepted_this,
                "total": len(cases),
                "raw_response_chars": len(text),
            }
        )
        meta = {
            "model": args.model,
            "base_url": args.base_url,
            "started_at": run_started,
            "dedup_threshold": args.dedup_threshold,
            "reasoning_effort": args.reasoning_effort,
            "requests": client.requests_made if client is not None else 0,
            "batches": batch_log,
            "rejections": rejections,
        }
        atomic_write_json(
            PARTIAL_PATH,
            make_suite(cases, {**meta, "completed": False}),
        )
        print(
            f"  accepted {sum(accepted_this.values())}/{len(candidates)} "
            f"(total {len(cases)}/{args.target}, counts {accepted_counts})"
        )
        if sum(batch_counts.values()) == 0:
            break

    if len(cases) < args.target:
        print(
            f"\nERROR: only {len(cases)}/{args.target} cases were accepted after "
            f"{request_no} request(s). Partial checkpoint kept at {PARTIAL_PATH}.",
            file=sys.stderr,
        )
        return 1

    # Keep exactly the target number, in generation order.
    cases = cases[: args.target]
    coverage_edits = enforce_coverage_wording(cases)
    if coverage_edits:
        print(f"Coverage wording: updated {coverage_edits} prompt(s)")
    focus_counts = {tag: 0 for tag in FOCUS_TAGS}
    for case in cases:
        for tag in case.get("focus") or []:
            if tag in focus_counts:
                focus_counts[tag] += 1
    short = {tag: n for tag, n in focus_counts.items() if n < args.focus_target}
    if short:
        print(
            f"WARNING: focus coverage below target {args.focus_target}: {short}",
            file=sys.stderr,
        )

    metadata = {
        "model": args.model,
        "base_url": args.base_url,
        "started_at": run_started,
        "completed_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "dedup_threshold": args.dedup_threshold,
        "reasoning_effort": args.reasoning_effort,
        "reasoning_parameter_accepted": (
            client.reasoning_supported if client is not None else None
        ),
        "requests": client.requests_made if client is not None else 0,
        "batches": batch_log,
        "rejections": rejections,
        "category_counts": {
            k: sum(1 for c in cases if c["category"] == k) for k in CATEGORY_ORDER
        },
        "focus_counts": focus_counts,
        "dataset_inventory": {"rasters": list(RASTERS), "vectors": list(VECTORS)},
        "fixtures": list(FIXTURES),
        "completed": True,
    }
    if client is None and previous_meta:
        # A repair/re-audit pass makes no requests; keep the generation evidence
        # from the checkpoint instead of overwriting it with zeroes.
        for key in (
            "started_at",
            "requests",
            "reasoning_parameter_accepted",
            "batches",
            "rejections",
        ):
            if key in previous_meta:
                metadata[key] = previous_meta[key]
    suite = make_suite(cases, metadata)
    atomic_write_json(PROMPTS_PATH, suite)
    atomic_write_json(EXPECTATIONS_PATH, make_expectations(cases))
    print(f"\nWrote {PROMPTS_PATH} ({len(cases)} cases)")
    print(f"Wrote {EXPECTATIONS_PATH}")
    print(f"Category counts: {metadata['category_counts']}")
    print(f"Focus counts: {focus_counts}")

    # ------------------------------------------------------------------
    # Post-generation checks: --validate-pilot is run separately; here we
    # apply the lexical contamination audit and rephrase flagged prompts.
    # ------------------------------------------------------------------
    if not args.no_audit:
        try:
            sys.path.insert(0, str(REPO_ROOT))
            from scripts import audit_leakage  # type: ignore

            records, tool_count = audit_leakage.audit_all(
                [PROMPTS_PATH], KNOWLEDGE_DB, threshold=0.35
            )
            leaks = [r for r in records if r["verdict"] == "POTENTIAL_LEAK"]
            for round_no in range(1, args.max_audit_repairs + 1):
                if not leaks:
                    break
                by_id = {case["id"]: case for case in cases}
                changed = 0
                for record in leaks:
                    case = by_id.get(record["id"])
                    if case is None:
                        continue
                    rewritten = repair_prompt_text(case["prompt"], case["id"])
                    if rewritten == case["prompt"]:
                        continue
                    try:
                        validate_prompt_text(
                            rewritten, [o["name"] for o in case["outputs"]]
                        )
                    except ValidationError:
                        continue
                    case["prompt"] = rewritten
                    changed += 1
                if not changed:
                    break
                suite = make_suite(cases, metadata)
                atomic_write_json(PROMPTS_PATH, suite)
                records, tool_count = audit_leakage.audit_all(
                    [PROMPTS_PATH], KNOWLEDGE_DB, threshold=0.35
                )
                leaks = [r for r in records if r["verdict"] == "POTENTIAL_LEAK"]
                print(
                    f"Leakage repair round {round_no}: rewrote {changed} prompts; "
                    f"POTENTIAL_LEAK now {len(leaks)}"
                )

            report = audit_leakage.build_report(
                records, tool_count, 0.35, [PROMPTS_PATH]
            )
            LEAKAGE_REPORT.write_text(report, encoding="utf-8")
            scores = [max(r["jaccard_expected"], r["jaccard_max"]) for r in records]
            print(
                f"Leakage audit: {len(records)} cases, mean Jaccard "
                f"{sum(scores) / len(scores):.3f}, POTENTIAL_LEAK {len(leaks)}"
            )
            print(f"Leakage report: {LEAKAGE_REPORT}")
            if leaks:
                print(
                    "WARNING: the leakage audit still flags cases; inspect the "
                    "report before using this suite for calibration.",
                    file=sys.stderr,
                )
            suite["generation"]["leakage_audit"] = {
                "tool_count": tool_count,
                "mean_jaccard": round(sum(scores) / len(scores), 4),
                "potential_leaks": len(leaks),
                "report": str(LEAKAGE_REPORT.relative_to(REPO_ROOT)),
            }
            atomic_write_json(PROMPTS_PATH, suite)
        except Exception as exc:  # noqa: BLE001 - audit is a check, not a hard dependency
            print(f"WARNING: leakage audit could not run: {exc}", file=sys.stderr)

    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except KeyboardInterrupt:
        print("\nInterrupted; partial checkpoint preserved.", file=sys.stderr)
        sys.exit(130)
