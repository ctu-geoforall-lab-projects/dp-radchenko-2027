from grass.tools import Tools
import io

tools = Tools()

tools.r_slope_aspect(
    elevation="elevation",
    slope="distill_slope_deg_raw",
    format="degrees",
    overwrite=True,
)

recode_rules = io.StringIO("0:5:1\n5:12:2\n12:*:3\n")

tools.r_recode(
    input="distill_slope_deg_raw",
    output="distill_slope_steepness_three",
    rules=recode_rules,
    overwrite=True,
)

tools.r_neighbors(
    input="distill_slope_steepness_three",
    output="distill_slope_steepness_mode3x3",
    method="mode",
    size=3,
    overwrite=True,
)
