import io

import grass.script
from grass.tools import Tools

tools = Tools()

# Soils is an integer raster. Categories 1-15 -> 1, 16-30 -> 2,
# and all remaining categories -> 3.
rules = io.StringIO(
    "1 thru 15 = 1\n"
    "16 thru 30 = 2\n"
    "* = 3\n"
)

with grass.script.RegionManager():
    tools.g_region(raster="soils")
    tools.r_reclass(
        input="soils",
        output="distill_soils_three_groups",
        rules=rules,
        title="Soils distilled into three groups",
    )
    tools.r_mapcalc(
        expression=(
            "distill_soils_three_groups_standalone = "
            "distill_soils_three_groups"
        )
    )
