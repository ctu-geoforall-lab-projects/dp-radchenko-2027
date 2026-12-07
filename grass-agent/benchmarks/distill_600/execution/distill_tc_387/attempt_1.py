from grass.tools import Tools
tools = Tools()

tools.r_slope_aspect(
    elevation="elevation",
    aspect="distill_elev_aspect_base",
    format="degrees",
    overwrite=True,
)

tools.r_mapcalc(
    expression="distill_south_elev120_zone = if(distill_elev_aspect_base >= 135 && distill_elev_aspect_base <= 225 && elevation > 120, 1, null())",
    overwrite=True,
)

tools.r_to_vect(
    input="distill_south_elev120_zone",
    output="distill_south_elev120_polys",
    type="area",
    overwrite=True,
)
