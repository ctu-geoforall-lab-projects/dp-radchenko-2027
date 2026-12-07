from grass.tools import Tools
tools = Tools()

# Slope (degrees) from elevation surface
tools.r_slope_aspect(
    elevation="elevation",
    slope="bench_steep_slope",
    format="degrees",
)

# Reclassify: steep areas > 15 degrees
tools.r_mapcalc(
    expression="steep_reclass = if(bench_steep_slope > 15, 1, null())"
)

# Convert reclassified raster to vector polygons (area features)
tools.r_to_vect(
    input="steep_reclass",
    output="bench_steep",
    type="area",
)
