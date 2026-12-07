from grass.tools import Tools
tools = Tools()

import io

tools.r_slope_aspect(
    elevation="elevation",
    slope="distill_slope_deg_for_3tiers",
    format="degrees"
)

recode_rules = io.StringIO(
    "0:3.5:1\n"
    "3.5:10.0:2\n"
    "10.0:90.0:3\n"
)

tools.r_recode(
    input="distill_slope_deg_for_3tiers",
    output="distill_slope_three_tiers_recoded",
    rules=recode_rules
)
