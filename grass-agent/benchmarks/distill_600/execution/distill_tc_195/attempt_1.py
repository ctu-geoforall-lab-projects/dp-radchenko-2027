from grass.tools import Tools
tools = Tools()

tools.r_slope_aspect(
    elevation="elevation",
    aspect="distill_aspect_deg_surface",
    format="degrees",
    precision="FCELL",
)

tools.r_mapcalc(
    expression="distill_aspect_northness_float = cos(distill_aspect_deg_surface * 3.141592653589793 / 180.0)"
)
