from grass.tools import Tools
tools = Tools()

tools.r_slope_aspect(
    elevation="elevation",
    slope="distill_elev_slope_deg_raw",
    format="degrees",
)

tools.r_mapcalc(
    expression=(
        "distill_steep12_elev110_mask = "
        "if(distill_elev_slope_deg_raw > 12 && elevation > 110, 1, null())"
    )
)
