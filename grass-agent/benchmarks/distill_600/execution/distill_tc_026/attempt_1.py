import io
from grass.tools import Tools

tools = Tools()

# Reclassify the geology raster (CELL map) with explicit class rules.
# 217 and 262 -> 1, 405 and 583 -> 2, everything else -> 0
rules = io.StringIO(
    "217 = 1\n"
    "262 = 1\n"
    "405 = 2\n"
    "583 = 2\n"
    "* = 0\n"
    "end\n"
)

tools.r_reclass(
    input="geology",
    output="distill_geology_reclassed",
    rules=rules,
    title="Geology reclassified: 217/262 -> 1, 405/583 -> 2, all else -> 0",
)

# Clump contiguous areas of the reclassified geology map
tools.r_clump(
    input="distill_geology_reclassed",
    output="distill_geology_clumped_zones",
    title="Clumped contiguous zones of reclassified geology",
)
