import io
from grass.tools import Tools

tools = Tools()

tools.r_slope_aspect(
    elevation="elevation",
    slope="distill_slope_deg_for_reclass",
    format="degrees",
    overwrite=True,
)

rules = io.StringIO("0:5:1\n5:15:2\n15:*:3\n")

tools.r_recode(
    input="distill_slope_deg_for_reclass",
    output="distill_slope_three_int_tiers",
    rules=rules,
    title="Slope reclassified into three integer tiers",
    overwrite=True,
)
