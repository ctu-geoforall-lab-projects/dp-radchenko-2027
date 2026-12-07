from grass.tools import Tools
tools = Tools()

tools.r_slope_aspect(
    elevation="elevation",
    aspect="distill_aspect_for_eastness",
    format="degrees",
    overwrite=True,
)

tools.r_mapcalc(
    expression="distill_eastness_float = if(distill_aspect_for_eastness > 0, sin(distill_aspect_for_eastness), null())",
    overwrite=True,
)
