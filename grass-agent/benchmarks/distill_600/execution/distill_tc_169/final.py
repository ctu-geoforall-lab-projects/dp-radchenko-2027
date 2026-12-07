from grass.tools import Tools
tools = Tools()

import io

tools.r_slope_aspect(
    elevation="elevation",
    slope="distill_slope_deg_for_classes",
    format="degrees",
)

rules = io.StringIO("0:3:1\n3:8:2\n8:15:3\n15:*:4\n")
tools.r_recode(
    input="distill_slope_deg_for_classes",
    output="distill_slope_four_steepness_bins",
    rules=rules,
)
