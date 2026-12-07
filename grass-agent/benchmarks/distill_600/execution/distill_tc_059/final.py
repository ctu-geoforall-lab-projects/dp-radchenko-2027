from grass.tools import Tools
import io

tools = Tools()

# Explicit reclass rules: 2-10 -> 1, 12-20 -> 2, all others -> NULL.
# basins is a CELL (integer) raster, so r.reclass is appropriate.
rules = io.StringIO(
    "2 thru 10 = 1\n"
    "12 thru 20 = 2\n"
    "* = NULL\n"
    "end\n"
)

tools.r_reclass(
    input="basins",
    output="distill_basins_reclass_two",
    rules=rules,
    title="Basins reclassified into class 1 (2-10) and class 2 (12-20)",
)

tools.r_to_vect(
    input="distill_basins_reclass_two",
    output="distill_basins_two_polys",
    type="area",
)
