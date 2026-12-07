from grass.tools import Tools
import io

tools = Tools()

tools.r_slope_aspect(
    elevation="elevation",
    slope="distill_slope_deg_for_4bins",
    format="degrees",
)

rules = io.StringIO(
    "0:3:1\n"
    "3:8:2\n"
    "8:15:3\n"
    "15:*:4\n"
)

tools.r_recode(
    input="distill_slope_deg_for_4bins",
    output="distill_slope_4bins_coded",
    rules=rules,
)
