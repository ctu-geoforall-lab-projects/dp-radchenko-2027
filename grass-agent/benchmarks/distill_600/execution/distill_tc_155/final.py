from grass.tools import Tools
tools = Tools()

tools.r_slope_aspect(
    elevation="elevation",
    slope="distill_slope_deg_continuous",
    format="degrees",
)

tools.r_mapcalc(
    expression="distill_elev_weighted_cos_slope = if(elevation > 90, cos(distill_slope_deg_continuous * 3.141592653589793 / 180.0) * elevation / 100.0, null())"
)
