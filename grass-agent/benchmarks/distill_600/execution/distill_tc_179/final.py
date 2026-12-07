from grass.tools import Tools
tools = Tools()
import io
import grass.script

rules = io.StringIO(
    "1 thru 15 = 1\n"
    "16 thru 30 = 2\n"
    "31 thru 50 = 3\n"
    "* = NULL\n"
)

with grass.script.RegionManager():
    tools.g_region(raster="soils")
    tools.r_reclass(
        input="soils",
        output="distill_soils_three_masked_tiers",
        rules=rules,
        title="Soils reclassified into three masked tiers"
    )
    tools.r_neighbors(
        input="distill_soils_three_masked_tiers",
        output="distill_soils_tiers_mode3x3",
        size=3,
        method="mode"
    )
