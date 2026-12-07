from grass.tools import Tools
import io

tools = Tools()

# 1. Derive slope in degrees from the elevation raster
tools.r_slope_aspect(
    elevation="elevation",
    slope="distill_slope_for_recode",
    format="degrees",
    precision="FCELL",
    overwrite=True,
)

# 2. Recode the floating-point slope into discrete risk tiers (explicit class rules)
recode_rules = io.StringIO(
    "0.0:2.5:1\n"
    "2.5:7.5:2\n"
    "7.5:15.0:3\n"
    "15.0:*:4\n"
)

tools.r_recode(
    input="distill_slope_for_recode",
    output="distill_slope_risk_tiers",
    rules=recode_rules,
    title="Slope risk tiers (1: 0-2.5, 2: 2.5-7.5, 3: 7.5-15, 4: >15 deg)",
    overwrite=True,
)

# 3. Convert to a standalone raster; cells below 100 m elevation are set to 0
tools.r_mapcalc(
    expression="distill_slope_risk_above_100m = if(elevation < 100, 0, distill_slope_risk_tiers)",
    overwrite=True,
)
