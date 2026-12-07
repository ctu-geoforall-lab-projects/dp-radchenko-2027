#!/usr/bin/env python3
"""Read-only audit of the 600-case distillation suite.

Checks
------
1. ``v.extract`` centroid mismatch: a centroid/point task whose tool path
   contains ``v.extract`` without ``v.type``.
2. Disfluencies and raster-only layers used as vector inputs.
3. Real GRASS schema/layer verification against ``nc_basic_spm_grass7`` using
   ``g.list`` and ``v.info -c`` in a temporary mapset.
4. Expectation consistency between ``prompts_600.json`` and
   ``distill_expectations_600.json``.

The script never writes to either JSON file and never modifies PERMANENT.
Run with ``--strict`` to exit non-zero when hard findings exist.
"""

from __future__ import annotations

import argparse
import json
import os
import re
import subprocess
import sys
from collections import Counter, defaultdict
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
DEFAULT_PROMPTS = REPO_ROOT / "benchmarks" / "distill_600" / "prompts_600.json"
DEFAULT_EXPECTATIONS = REPO_ROOT / "benchmarks" / "distill_600" / "distill_expectations_600.json"
DEFAULT_DATASET = Path.home() / "grassdata" / "nc_basic_spm_grass7"

RASTER_ONLY = ("lakes", "elevation", "landuse", "soils", "aspect", "slope")
ALL_RASTERS = {
    "basins",
    "elevation",
    "elevation_shade",
    "geology",
    "lakes",
    "landuse",
    "soils",
}
ALL_VECTORS = {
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
}
FIXTURES = {
    "boundary.shp",
    "dense_forest.geojson",
    "elevation.tif",
    "parcels.gpkg",
    "points.geojson",
    "roads.shp",
    "schools.geojson",
    "schools.shp",
}

# Uppercase words that are acronyms, units, or product names rather than
# attribute columns.  Keep this narrow: "FIPS" is deliberately NOT excluded
# because it is a plausible column that is absent from census.
ACRONYMS = {
    "AMSL",
    "API",
    "CRS",
    "CSV",
    "DBSCAN",
    "DEM",
    "EPSG",
    "GIS",
    "GRASS",
    "IDW",
    "JSON",
    "KDE",
    "KMEANS",
    "NC",
    "NDVI",
    "NODATA",
    "OGR",
    "PDF",
    "RGB",
    "SQL",
    "TIFF",
    "TIN",
    "USA",
    "UTM",
    "VORONOI",
}

DISFLUENCY_PATTERNS = (
    ("—specifically", re.compile(r"—\s*specifically", re.I)),
    (", specifically", re.compile(r",\s*specifically", re.I)),
    ("or rather", re.compile(r"\bor rather\b", re.I)),
    ("converted or", re.compile(r"\bconverted or\b", re.I)),
    ("actually,", re.compile(r"\bactually,\s*", re.I)),
    ("instead,", re.compile(r"\binstead,\s*", re.I)),
)

VECTOR_GEOMETRY_NOUN = re.compile(
    r"\b(?:the\s+)?(lakes|elevation|landuse|soils|aspect|slope)\s+"
    r"(?:vector|polygon|polygons|point|points|line|lines)\b",
    re.I,
)
VECTOR_ONLY_VERB = re.compile(
    r"\b(select|overlay|dissolve|spatially join|intersect)\b", re.I
)
CONVERSION_WORDS = re.compile(
    r"\b(raster|grid|cells?|rasteriz\w*|convert\w*|vectoriz\w*|polygoniz\w*|"
    r"reclass\w*|resampl\w*|map algebra|mask|zonal|statistic\w*)\b",
    re.I,
)
QUOTED_RE = re.compile(r"`([^`]+)`|\"([^\"]+)\"|'([^']+)'")
UPPER_RE = re.compile(r"\b[A-Z][A-Z0-9_]{1,}\b")
MAP_LIKE_RE = re.compile(r"^[a-z][a-z0-9_]{2,}$")
COLUMN_LIKE_RE = re.compile(r"^[A-Za-z_][A-Za-z0-9_]{1,}$")
CENTROID_RE = re.compile(r"\bcentroids?\b", re.I)

GROUPS = (
    ("v_extract_centroid_direct", "Check 1: v.extract centroid (direct)", True),
    ("v_extract_centroid_nested", "Check 1: v.extract centroid (nested path)", True),
    (
        "v_extract_centroid_mixed",
        "Check 1: v.extract + converter alternative (review)",
        False,
    ),
    ("disfluency", "Check 2: self-correction / disfluency", True),
    ("raster_as_vector", "Check 2: raster-only layer used as vector", True),
    ("unknown_column", "Check 3: column not found", True),
    ("unknown_map", "Check 3: map name not found", True),
    ("schema_warning", "Check 3: dataset schema warning", False),
    ("expectation_mismatch", "Check 4: expectation inconsistency", True),
)
GROUP_TITLES = {key: title for key, title, _hard in GROUPS}
HARD_GROUPS = {key for key, _title, hard in GROUPS if hard}


def one_line(text: str) -> str:
    return re.sub(r"\s+", " ", text).strip()


def snippet(text: str, start: int = 0, end: int | None = None, limit: int = 140) -> str:
    """One-line excerpt centred on a match."""
    if not text:
        return ""
    end = end if end is not None else start
    left = max(0, start - max(20, limit // 3))
    right = min(len(text), end + max(30, limit // 2))
    piece = one_line(text[left:right])
    prefix = "…" if left > 0 else ""
    suffix = "…" if right < len(text) else ""
    if len(piece) > limit:
        piece = piece[: limit - 1] + "…"
    return f"{prefix}{piece}{suffix}"


def add_issue(issues, group: str, case_id: str, prompt: str, detail: str, start=0, end=None):
    if not any(i["group"] == group and i["id"] == case_id for i in issues):
        issues.append(
            {
                "group": group,
                "id": case_id,
                "snippet": snippet(prompt, start, end),
                "detail": detail,
            }
        )


# ---------------------------------------------------------------------------
# Read-only GRASS queries
# ---------------------------------------------------------------------------


def run_grass(dataset: Path, grass_bin: str, args: list[str], timeout: int = 120):
    command = [
        grass_bin,
        "--tmp-mapset",
        str(dataset),
        "--exec",
        *args,
    ]
    env = dict(os.environ)
    env.setdefault("GRASS_OVERWRITE", "0")
    completed = subprocess.run(
        command,
        capture_output=True,
        text=True,
        timeout=timeout,
        env=env,
    )
    return completed.returncode, completed.stdout, completed.stderr


def load_schema(dataset: Path, grass_bin: str):
    rc, stdout, stderr = run_grass(dataset, grass_bin, ["g.list", "type=vector"])
    if rc != 0:
        raise SystemExit(
            "Could not list vector maps with g.list:\n"
            f"{stderr.strip() or stdout.strip()}"
        )
    vector_names = [line.strip() for line in stdout.splitlines() if line.strip()]
    columns: dict[str, set[str]] = {}
    errors: dict[str, str] = {}
    for name in vector_names:
        rc, stdout, stderr = run_grass(
            dataset, grass_bin, ["v.info", "-c", f"map={name}@PERMANENT"]
        )
        if rc != 0:
            message = one_line(stderr or stdout)
            errors[name] = message
            columns[name] = set()
            continue
        found: set[str] = set()
        for line in stdout.splitlines():
            if "|" not in line:
                continue
            _kind, column = line.split("|", 1)
            column = column.strip()
            if column:
                found.add(column)
        columns[name] = found
    return vector_names, columns, errors


# ---------------------------------------------------------------------------
# Prompt parsing helpers
# ---------------------------------------------------------------------------


def flatten_tools(entries) -> list[str]:
    names: list[str] = []
    for entry in entries or []:
        if isinstance(entry, (list, tuple)):
            names.extend(str(x) for x in entry)
        else:
            names.append(str(entry))
    return names


def top_level_steps(entries) -> list:
    return list(entries or [])


def case_geometry(case: dict, expected_case: dict) -> set[str]:
    geometry: set[str] = set()
    for output in (expected_case.get("outputs") or {}).values():
        if isinstance(output, dict) and output.get("geometry"):
            geometry.add(str(output["geometry"]).lower())
    if geometry:
        return geometry
    for output in case.get("outputs") or []:
        if output.get("geometry"):
            geometry.add(str(output["geometry"]).lower())
    return geometry


def is_centroid_case(case: dict) -> bool:
    if CENTROID_RE.search(case.get("prompt", "")):
        return True
    return any(
        "centroid" in str(output.get("name", "")).lower()
        for output in case.get("outputs") or []
    )


def referenced_vectors(prompt: str, expected_tools) -> set[str]:
    found = {
        name
        for name in ALL_VECTORS
        if re.search(rf"\b{re.escape(name)}\b", prompt, re.I)
    }
    # "geology" is both a raster and a vector.  Keep it only when the prompt
    # says "geology vector/polygon/..." or the task is vector-only.
    if "geology" in found:
        vector_context = re.search(
            r"\bgeology\s+(?:vector|polygon|polygons|point|points|line|lines)\b",
            prompt,
            re.I,
        )
        raster_context = re.search(r"\bgeology\s+raster\b", prompt, re.I)
        tools = flatten_tools(expected_tools)
        if raster_context and not vector_context:
            found.discard("geology")
        elif not vector_context and tools and not any(t.startswith("v.") for t in tools):
            found.discard("geology")
    return found


def introduced_as_new_column(prompt: str, start: int) -> bool:
    prefix = prompt[max(0, start - 100) : start].lower()
    # Require an explicit column/field/attribute object.  "Create a continuous
    # elevation surface ... V_FT" is not a new column, while "create a new
    # column AREA" and "prefixed with 'el'" are.
    return bool(
        re.search(
            r"\b(add|create|new|populate)\b[^.!?]{0,70}"
            r"\b(column|field|attribute)\b[^.!?]{0,45}$",
            prefix,
        )
        or re.search(r"\b(prefixed with|prefix(?:ed)? with)\b[^.!?]{0,45}$", prefix)
    )


def is_value_context(prompt: str, start: int) -> bool:
    prefix = prompt[max(0, start - 35) : start].lower()
    return bool(
        re.search(
            r"\b(equals|is|is equal to|where[^.]{0,25}=)\s*$",
            prefix,
        )
    )


def quoted_tokens(prompt: str):
    for match in QUOTED_RE.finditer(prompt):
        value = next((group for group in match.groups() if group is not None), "")
        if value:
            yield value, match.start(), match.end()


def column_candidates(prompt: str):
    """Yield (token, start, end) for column-like names.

    Includes uppercase names and backticked/quoted lowercase or mixed-case
    names adjacent to column/field/attribute/where.
    """
    seen: set[tuple[str, int]] = set()

    for match in UPPER_RE.finditer(prompt):
        token = match.group(0)
        if token in ACRONYMS:
            continue
        if introduced_as_new_column(prompt, match.start()):
            continue
        if is_value_context(prompt, match.start()):
            continue
        seen.add((token, match.start()))
        yield token, match.start(), match.end()

    for value, start, end in quoted_tokens(prompt):
        token = value.strip()
        if not COLUMN_LIKE_RE.match(token):
            continue
        if token.upper() in ACRONYMS:
            continue
        window = prompt[max(0, start - 70) : min(len(prompt), end + 70)].lower()
        if not re.search(r"\b(column|field|attribute|where)\b", window):
            continue
        if introduced_as_new_column(prompt, start):
            continue
        if is_value_context(prompt, start):
            continue
        if re.search(
            r"\b(prefixed with|prefix|named|called)\s*$",
            prompt[max(0, start - 40) : start].lower(),
        ):
            continue
        key = (token, start)
        if key not in seen:
            seen.add(key)
            yield token, start, end


def quoted_map_candidates(prompt: str):
    for value, start, end in quoted_tokens(prompt):
        token = value.strip()
        if not MAP_LIKE_RE.match(token):
            continue
        window = prompt[max(0, start - 70) : min(len(prompt), end + 70)].lower()
        if not re.search(r"\b(map|layer|vector|raster|named|called)\b", window):
            continue
        if is_value_context(prompt, start):
            continue
        if re.search(
            r"\b(prefixed with|prefix|named|called)\s*$",
            prompt[max(0, start - 40) : start].lower(),
        ):
            continue
        yield token, start, end


# ---------------------------------------------------------------------------
# Checks
# ---------------------------------------------------------------------------


def check_extract(cases, expectations, issues):
    for case in cases:
        case_id = case["id"]
        if not is_centroid_case(case):
            continue
        if not is_centroid_case(case):
            continue
        # Declared geometry is recorded for the detail line; the centroid
        # wording is the gate because extracting an existing point layer with
        # v.extract is valid and must not be flagged.
        geometry = case_geometry(case, expectations.get(case_id) or {})
        steps = top_level_steps(case.get("expected_tools"))
        prompt = case.get("prompt", "")
        for index, step in enumerate(steps):
            names = [step] if isinstance(step, str) else list(step)
            if "v.extract" not in names:
                continue
            # v.to.points is an accepted centroid-to-point converter alongside
            # v.type.  Either one makes the v.extract path safe enough to review
            # rather than fail.
            has_converter = any(t in names for t in ("v.type", "v.to.points"))
            later_centroid_tool = any(
                any(t in flatten_tools(later) for t in ("v.to.points", "v.type", "v.centroids"))
                for later in steps[index + 1 :]
            )
            if not has_converter and later_centroid_tool and index == 0:
                # The first v.extract is probably the area-selection step; the
                # later step is the one that creates centroids.
                continue
            detail = f"step {index + 1}: {names}; geometry={sorted(geometry)}"
            if has_converter:
                add_issue(
                    issues,
                    "v_extract_centroid_mixed",
                    case_id,
                    prompt,
                    detail + "; nested alternative includes a centroid converter "
                    "(v.type/v.to.points)",
                )
            elif isinstance(step, list) and len(step) > 1:
                add_issue(
                    issues,
                    "v_extract_centroid_nested",
                    case_id,
                    prompt,
                    detail + "; centroid path contains v.extract without v.type",
                )
            else:
                add_issue(
                    issues,
                    "v_extract_centroid_direct",
                    case_id,
                    prompt,
                    detail + "; centroid path is v.extract without v.type",
                )


def check_disfluency(cases, issues):
    for case in cases:
        prompt = case.get("prompt", "")
        hits = []
        first = None
        for label, pattern in DISFLUENCY_PATTERNS:
            match = pattern.search(prompt)
            if match:
                hits.append(label)
                if first is None:
                    first = match
        if hits:
            add_issue(
                issues,
                "disfluency",
                case["id"],
                prompt,
                ", ".join(hits),
                first.start(),
                first.end(),
            )


def check_raster_as_vector(cases, issues):
    for case in cases:
        prompt = case.get("prompt", "")
        match = VECTOR_GEOMETRY_NOUN.search(prompt)
        if match:
            add_issue(
                issues,
                "raster_as_vector",
                case["id"],
                prompt,
                f"raster name followed by vector noun: {match.group(0)!r}",
                match.start(),
                match.end(),
            )
            continue

        for verb_match in VECTOR_ONLY_VERB.finditer(prompt):
            clause_start = max(0, prompt.rfind(".", 0, verb_match.start()) + 1)
            clause_end = prompt.find(".", verb_match.end())
            if clause_end < 0:
                clause_end = len(prompt)
            clause = prompt[clause_start:clause_end]
            layer_match = re.search(
                r"\b(" + "|".join(RASTER_ONLY) + r")\b", clause, re.I
            )
            if not layer_match:
                continue
            if CONVERSION_WORDS.search(clause):
                continue
            add_issue(
                issues,
                "raster_as_vector",
                case["id"],
                prompt,
                f"vector verb {verb_match.group(0)!r} applied to raster-only "
                f"{layer_match.group(0)!r} without conversion wording",
                verb_match.start(),
                verb_match.end(),
            )
            break


def check_schema(cases, expectations, issues, vector_columns, schema_errors, vector_names):
    all_columns = set().union(*vector_columns.values()) if vector_columns else set()
    known_maps = set(ALL_RASTERS) | set(ALL_VECTORS) | set(FIXTURES)
    for case in cases:
        known_maps.update(str(o.get("name", "")) for o in case.get("outputs") or [])

    for name, message in schema_errors.items():
        add_issue(
            issues,
            "schema_warning",
            "(dataset)",
            "",
            f"{name}: {message}",
        )

    for case in cases:
        case_id = case["id"]
        prompt = case.get("prompt", "")
        refs = referenced_vectors(prompt, case.get("expected_tools"))
        ref_columns = set()
        for name in refs:
            ref_columns |= vector_columns.get(name, set())
        available_maps = ", ".join(sorted(refs)) or "(none detected)"

        for token, start, end in column_candidates(prompt):
            columns = ref_columns if refs else all_columns
            if token in columns:
                continue
            detail = f"{token!r} not on {available_maps}"
            if "boundary_region" in refs and not vector_columns.get("boundary_region"):
                detail += "; boundary_region has no attribute table"
            add_issue(
                issues,
                "unknown_column",
                case_id,
                prompt,
                detail,
                start,
                end,
            )

        for token, start, end in quoted_map_candidates(prompt):
            if token in known_maps or token in all_columns:
                continue
            add_issue(
                issues,
                "unknown_map",
                case_id,
                prompt,
                f"quoted map-like name {token!r} is not in the dataset, fixtures, "
                "columns, or outputs",
                start,
                end,
            )


def check_expectations(cases, expectations_doc, generation, issues):
    prompt_ids = [case["id"] for case in cases]
    expected_cases = expectations_doc.get("cases") or {}
    expected_ids = list(expected_cases)
    prompt_set, expected_set = set(prompt_ids), set(expected_ids)

    for case_id in sorted(prompt_set - expected_set):
        add_issue(issues, "expectation_mismatch", case_id, "", "missing from expectations file")
    for case_id in sorted(expected_set - prompt_set):
        add_issue(issues, "expectation_mismatch", case_id, "", "missing from prompts file")
    for case_id, count in Counter(prompt_ids).items():
        if count > 1:
            add_issue(issues, "expectation_mismatch", case_id, "", f"duplicate prompt ID ({count})")
    for case_id, count in Counter(expected_ids).items():
        if count > 1:
            add_issue(issues, "expectation_mismatch", case_id, "", f"duplicate expectation ID ({count})")

    expected_sequence = [f"distill_tc_{index:03d}" for index in range(1, len(cases) + 1)]
    if prompt_ids != expected_sequence:
        add_issue(
            issues,
            "expectation_mismatch",
            "(sequence)",
            "",
            "prompt IDs are not sequential distill_tc_001..N",
        )

    category_counts = Counter(case.get("category", "") for case in cases)
    focus_counts = Counter(
        tag for case in cases for tag in (case.get("focus") or [])
    )
    tier_counts = Counter(case.get("tier") for case in cases)

    expected_categories = {"single_tool": 270, "multi_step": 240, "edge_case": 90}
    if category_counts != Counter(expected_categories):
        add_issue(
            issues,
            "expectation_mismatch",
            "(categories)",
            "",
            f"category counts {dict(category_counts)} != {expected_categories}",
        )
    recorded_categories = generation.get("category_counts")
    if recorded_categories and dict(category_counts) != dict(recorded_categories):
        add_issue(
            issues,
            "expectation_mismatch",
            "(categories)",
            "",
            f"category counts {dict(category_counts)} != generation metadata "
            f"{recorded_categories}",
        )
    recorded_focus = generation.get("focus_counts")
    if recorded_focus and dict(focus_counts) != dict(recorded_focus):
        add_issue(
            issues,
            "expectation_mismatch",
            "(focus)",
            "",
            f"focus counts {dict(focus_counts)} != generation metadata {recorded_focus}",
        )
    expected_tiers = Counter({1: category_counts.get("single_tool", 0), 2: category_counts.get("multi_step", 0) + category_counts.get("edge_case", 0)})
    if tier_counts != expected_tiers:
        add_issue(
            issues,
            "expectation_mismatch",
            "(tiers)",
            "",
            f"tier counts {dict(tier_counts)} != derived {dict(expected_tiers)}",
        )

    if expectations_doc.get("version") and not isinstance(expectations_doc.get("version"), str):
        add_issue(issues, "expectation_mismatch", "(expectations)", "", "version is not a string")

    for case in cases:
        case_id = case["id"]
        prompt = case.get("prompt", "")
        prompt_outputs = {
            str(output.get("name", "")) for output in case.get("outputs") or []
        }
        expected_outputs = set((expected_cases.get(case_id) or {}).get("outputs") or {})
        if not prompt_outputs:
            add_issue(issues, "expectation_mismatch", case_id, prompt, "no prompt outputs")
        if not expected_outputs:
            add_issue(issues, "expectation_mismatch", case_id, prompt, "no expected outputs")
        for name in sorted(prompt_outputs - expected_outputs):
            add_issue(
                issues,
                "expectation_mismatch",
                case_id,
                prompt,
                f"prompt output {name!r} missing from expectations",
            )
        for name in sorted(expected_outputs - prompt_outputs):
            add_issue(
                issues,
                "expectation_mismatch",
                case_id,
                prompt,
                f"expected output {name!r} missing from prompt outputs",
            )
        for name in sorted(expected_outputs | prompt_outputs):
            if not name.startswith("distill_"):
                add_issue(
                    issues,
                    "expectation_mismatch",
                    case_id,
                    prompt,
                    f"output {name!r} does not start with 'distill_'",
                )
            if name and name not in prompt:
                add_issue(
                    issues,
                    "expectation_mismatch",
                    case_id,
                    prompt,
                    f"output {name!r} does not appear verbatim in the prompt",
                )
        if case.get("tier") not in (1, 2):
            add_issue(issues, "expectation_mismatch", case_id, prompt, "tier is not 1 or 2")
        if case.get("category") not in expected_categories:
            add_issue(issues, "expectation_mismatch", case_id, prompt, "invalid category")
        for tag in case.get("focus") or []:
            if tag not in {"region_alignment", "v_to_db_columns", "mapcalc_float", "reclass_rules", "vector_ops"}:
                add_issue(issues, "expectation_mismatch", case_id, prompt, f"unknown focus tag {tag!r}")

    if generation.get("completed") is not True:
        add_issue(issues, "expectation_mismatch", "(generation)", "", "generation.completed is not true")


# ---------------------------------------------------------------------------
# Report
# ---------------------------------------------------------------------------


def print_report(issues, cases, vector_names, schema_errors, snippet_len):
    by_group = defaultdict(list)
    for issue in issues:
        by_group[issue["group"]].append(issue)

    print("\nRead-only distillation audit")
    print(f"  cases: {len(cases)}")
    print(f"  vector maps queried: {len(vector_names)}")
    print(f"  schema errors: {len(schema_errors)}")
    print("\nSummary")
    width = max(len(title) for _key, title, _hard in GROUPS) + 2
    print(f"  {'group':{width}} {'count':>5}  {'severity'}")
    print(f"  {'-' * width} {'-' * 5}  {'-' * 8}")
    for key, title, hard in GROUPS:
        count = len({issue['id'] for issue in by_group.get(key, [])})
        severity = "hard" if hard else "note"
        print(f"  {title:{width}} {count:5d}  {severity}")
    hard_count = len({issue['id'] for issue in issues if issue['group'] in HARD_GROUPS})
    print(f"  {'TOTAL hard findings':{width}} {hard_count:5d}")

    for key, title, hard in GROUPS:
        group_issues = sorted(by_group.get(key, []), key=lambda item: item["id"])
        if not group_issues:
            continue
        print(f"\n[{title}]  {len(group_issues)} finding(s)")
        for issue in group_issues:
            text = issue["snippet"] or "(no prompt text)"
            detail = issue["detail"]
            print(f"  {issue['id']} — {text}" + (f"  |  {detail}" if detail else ""))
    return hard_count


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--prompts", default=str(DEFAULT_PROMPTS))
    parser.add_argument("--expectations", default=str(DEFAULT_EXPECTATIONS))
    parser.add_argument("--dataset", default=str(DEFAULT_DATASET))
    parser.add_argument("--grass", default="grass")
    parser.add_argument("--snippet-len", type=int, default=140)
    parser.add_argument("--strict", action="store_true")
    args = parser.parse_args(argv)

    prompts_path = Path(args.prompts).expanduser().resolve()
    expectations_path = Path(args.expectations).expanduser().resolve()
    dataset = Path(args.dataset).expanduser().resolve()

    if not prompts_path.is_file():
        raise SystemExit(f"prompt file not found: {prompts_path}")
    if not expectations_path.is_file():
        raise SystemExit(f"expectations file not found: {expectations_path}")
    if not (dataset / "PERMANENT").is_dir():
        raise SystemExit(f"dataset has no PERMANENT mapset: {dataset}")

    prompts_doc = json.loads(prompts_path.read_text(encoding="utf-8"))
    expectations_doc = json.loads(expectations_path.read_text(encoding="utf-8"))
    cases = list(prompts_doc.get("test_cases") or [])
    generation = prompts_doc.get("generation") or {}

    print(f"Querying {dataset} with {args.grass} --tmp-mapset ...")
    vector_names, vector_columns, schema_errors = load_schema(dataset, args.grass)
    print(f"  g.list: {len(vector_names)} vector maps")
    if schema_errors:
        for name, message in schema_errors.items():
            print(f"  {name}: {message}")

    issues: list[dict] = []
    check_extract(cases, expectations_doc.get("cases") or {}, issues)
    check_disfluency(cases, issues)
    check_raster_as_vector(cases, issues)
    check_schema(
        cases,
        expectations_doc.get("cases") or {},
        issues,
        vector_columns,
        schema_errors,
        vector_names,
    )
    check_expectations(cases, expectations_doc, generation, issues)

    hard_count = print_report(
        issues, cases, vector_names, schema_errors, args.snippet_len
    )
    if args.strict:
        if hard_count:
            print(f"\nStrict: on; {hard_count} hard finding(s); exiting 1.")
            return 1
        print("\nStrict: on; 0 hard findings; exiting 0.")
        return 0
    print("\nStrict: off; exiting 0.")
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except KeyboardInterrupt:
        sys.exit(130)
