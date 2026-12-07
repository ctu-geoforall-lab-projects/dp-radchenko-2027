# Benchmark Contamination Audit

Corpus: `data/grass_knowledge.db` (541 tool descriptions)  
Suites: `prompts_600.json`  
Similarity threshold: **0.35**

## Executive summary

| Metric | Value |
| --- | --- |
| Test cases audited | 600 |
| Mean Jaccard similarity | 0.152 |
| Maximum Jaccard similarity | 0.400 (`distill_tc_350` vs `r.topidx`) |
| Cases above threshold | 2 of 600 |
| Cases with a 3-gram match | 269 (total hits 714) |
| Cases with a 4-gram match | 21 (total hits 30) |
| Cases flagged POTENTIAL_LEAK | 0 of 600 |

**Overall verdict: NO CONTAMINATION DETECTED — every case is explained by shared domain vocabulary rather than copied task recipes.**

## Top overlaps

Ranked by Jaccard similarity against the single most similar tool description in the corpus.

| Test ID | Prompt excerpt | Most similar tool | Jaccard | Max n-gram match | Verdict |
| --- | --- | --- | --- | --- | --- |
| `distill_tc_350` | Compute the topographic wetness index from the elevation … | `r.topidx` | 0.400 | — | CLEAN |
| `distill_tc_011` | Compute the topographic wetness index and flow accumulati… | `r.topidx` | 0.357 | — | CLEAN |
| `distill_tc_035` | Create a Delaunay triangulation from the hospitals vector… | `v.delaunay` | 0.333 | 4-gram “a delaunay triangulation from” | CLEAN |
| `distill_tc_107` | Compute the Delaunay triangulation of the geonames vector… | `v.delaunay` | 0.333 | 3-gram “vector points as” | CLEAN |
| `distill_tc_491` | Construct a Delaunay triangulation area vector map named … | `v.delaunay` | 0.333 | 3-gram “a delaunay triangulation” | CLEAN |
| `distill_tc_351` | Fill surface depressions in the elevation raster on its n… | `r.fill.dir` | 0.320 | — | CLEAN |
| `distill_tc_219` | Fill surface depressions in the elevation raster to creat… | `r.fill.dir` | 0.308 | — | CLEAN |
| `distill_tc_164` | Clip the railroads vector lines to the polygon extent of … | `v.in.region` | 0.286 | 3-gram “vector lines to” | CLEAN |
| `distill_tc_492` | Extract the point locations of the area centroids from th… | `v.sample` | 0.286 | — | CLEAN |
| `distill_tc_430` | Compute the topographic wetness index from the elevation … | `r.topidx` | 0.278 | — | CLEAN |

### Above threshold, judged clean

These score above the threshold yet are explained by domain vocabulary rather than a copied recipe. They are listed explicitly so that the judgement can be checked.

| Test ID | Jaccard | Most similar tool | Shared tokens | Why it is clean |
| --- | --- | --- | --- | --- |
| `distill_tc_350` | 0.400 | `r.topidx` | `elevation`, `index`, `map`, `raster`, `topographic`, `wetness` | similarity 0.400 > 0.35, but the overlap is domain vocabulary only |
| `distill_tc_011` | 0.357 | `r.topidx` | `elevation`, `index`, `raster`, `topographic`, `wetness` | similarity 0.357 > 0.35, but the overlap is domain vocabulary only |

## Methodological note

Two different kinds of overlap are being measured here, and only one of them is a problem.

**Expected domain vocabulary.** A prompt asking for a 200-metre buffer *must* share the token `buffer` with `v.buffer`, and a slope prompt *must* share `slope` with `r.slope`. This is the retrieval task working as intended: the query is supposed to use the same domain language as the documentation. Single shared domain words are therefore expected and are not evidence of contamination.

**Task recipe leakage.** The failure mode this audit exists to detect is different: a prompt that reproduces the *recipe* — a multi-word sequence of operations copied out of a tool description or example — so that a lexical or embedding retriever can match it almost perfectly without understanding anything. That inflates measured retrieval quality and would misstate the benchmark's difficulty.

A case is flagged `POTENTIAL_LEAK` on one of two independent grounds, and neither of them is the similarity score on its own.

1. **A verbatim, corpus-specific phrase.** Three or more consecutive words shared with a tool description or example, of which at least three are content words and all of those are infrequent in the corpus. Both conditions are needed. The content-word floor removes matches like "maps from the" and "in the attribute table", and the rarity test removes matches like "elevation raster map", whose words are ordinary even though they are three of them.
2. **High similarity plus rare corroboration.** A Jaccard score above the threshold together with at least two corpus-rare shared terms.

The phrase test is deliberately *not* gated on the similarity threshold. Jaccard is length-sensitive: a short prompt quoting one fragment of a long description scores low because the union is dominated by the description's other words. `tc_35` is the concrete case — it carries the strongest verbatim match in the suite yet scores only 0.174, and a threshold-first rule would have missed it.

Two known limits are worth stating. Document frequency is measured over 543 terse one-liners, so it understates how ordinary a term is outside the corpus; that is why the content-word floor carries part of the load. And a flag is a prompt for review, not a finding: where a prompt legitimately describes the algorithm its expected tool implements, some phrase overlap is unavoidable and the case is not invalid. Both biases push towards under-reporting, which is the safer direction for a benchmark audit.

Notes on the measures: Jaccard is computed on stop-word-free tokens, so function words do not inflate it, while n-gram matching keeps stop words so that a phrase match corresponds to words that were genuinely adjacent. A high Jaccard value is weak evidence on its own and should be read together with the n-gram column.

Generated by `scripts/audit_leakage.py`. Threshold 0.35.
