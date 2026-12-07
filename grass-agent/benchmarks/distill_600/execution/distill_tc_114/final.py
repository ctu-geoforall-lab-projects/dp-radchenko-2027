from grass.tools import Tools
import io

tools = Tools()

rules = io.StringIO(
    "1 thru 10 = 1\n"
    "11 thru 20 = 2\n"
    "* = 3\n"
    "end\n"
)

tools.r_reclass(
    input="basins",
    output="distill_basins_three_groups",
    rules=rules,
    title="Basins reclassified into three groups",
    overwrite=True,
)
