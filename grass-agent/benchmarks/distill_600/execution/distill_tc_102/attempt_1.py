from grass.tools import Tools
import io

tools = Tools()

tools.r_slope_aspect(
    elevation="elevation",
    slope="distill_slope_continuous_deg",
    format="degrees",
    precision="FCELL",
)

rules = io.StringIO(
    "0:3:1\n"
    "3:8:2\n"
    "8:15:3\n"
    "15:90:4\n"
)

tools.r_recode(
    input="distill_slope_continuous_deg",
    output="distill_slope_hazard_four",
    rules=rules,
    title="Slope hazard classes (1: 0-3, 2: 3-8, 3: 8-15, 4: 15-90 degrees)",
)

tools.r_neighbors(
    input="distill_slope_hazard_four",
    output="distill_slope_hazard_mode3x3",
    size=3,
    method="mode",
    title="Mode-filtered 3x3 slope hazard classes",
)
