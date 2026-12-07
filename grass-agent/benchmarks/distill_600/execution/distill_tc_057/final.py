from grass.tools import Tools
tools = Tools()

tools.r_slope_aspect(
    elevation="elevation",
    slope="distill_elev_slope_deg",
    aspect="distill_elev_aspect_deg",
    format="degrees",
    precision="DCELL",
)

tools.r_mapcalc(
    expression="distill_northness_index = cos(distill_elev_aspect_deg) * sin(distill_elev_slope_deg)"
)
