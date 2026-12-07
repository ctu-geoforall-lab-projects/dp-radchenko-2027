from grass.tools import Tools
tools = Tools()

# Binary raster: 1 where landuse == 5 (developed/urban), NULL elsewhere
tools.r_mapcalc(
    expression="distill_landuse_cat5_only = if(landuse == 5, 1, null())"
)

# Convert the valid (non-NULL) cells of the binary raster into vector area polygons
tools.r_to_vect(
    input="distill_landuse_cat5_only",
    output="distill_landuse_cat5_polys",
    type="area",
    column="value",
)
