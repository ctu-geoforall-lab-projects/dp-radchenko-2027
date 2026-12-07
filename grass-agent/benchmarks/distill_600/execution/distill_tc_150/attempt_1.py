from grass.tools import Tools
import io

tools = Tools()

reclass_rules = io.StringIO(
    "1 thru 12 = 1\n"
    "13 thru 24 = 2\n"
    "* = 3\n"
    "end\n"
)

tools.r_reclass(
    input="basins",
    output="distill_basins_three_macro",
    rules=reclass_rules,
    title="Macro basins (1-12 -> 1, 13-24 -> 2, other -> 3)",
)

tools.r_neighbors(
    input="distill_basins_three_macro",
    output="distill_basins_macro_mode3x3",
    method="mode",
    size=3,
    title="3x3 neighborhood mode of macro basins",
)
