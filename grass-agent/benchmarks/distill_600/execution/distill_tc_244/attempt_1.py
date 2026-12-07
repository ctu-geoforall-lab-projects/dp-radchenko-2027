from grass.tools import Tools
tools = Tools()

tools.r_slope_aspect(
    elevation="elevation",
    slope="distill_slope_deg_for_high_elev",
    format="degrees"
)

tools.r_mapcalc(
    expression="distill_steep_high_elev_mask = if(elevation > 120 && distill_slope_deg_for_high_elev > 10, 1, 0)"
)
