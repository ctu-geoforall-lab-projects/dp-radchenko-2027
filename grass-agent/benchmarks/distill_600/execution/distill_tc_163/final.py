from grass.tools import Tools
import io

tools = Tools()

rules = io.StringIO(
    "1 2 = 100\n"
    "3 thru 5 = 200\n"
    "* = 300\n"
)

tools.r_reclass(
    input="landuse",
    output="distill_landuse_hundred_tiers",
    rules=rules,
    title="Landuse reclassified into tiers 100, 200, 300",
)
