from grass.tools import Tools
tools = Tools()

# Compute slope (degrees) on the native grid of the elevation raster
tools.r_slope_aspect(
    elevation="elevation",
    slope="distill_slope_for_steep",
    format="degrees",
)

# Binary mask: 1 where slope > 12 degrees, NULL elsewhere
tools.r_mapcalc(
    expression="distill_steep_mask_12deg = if(distill_slope_for_steep > 12, 1, null())"
)

# Convert steep zones to vector polygons
tools.r_to_vect(
    input="distill_steep_mask_12deg",
    output="distill_steep_polys_12deg",
    type="area",
)
