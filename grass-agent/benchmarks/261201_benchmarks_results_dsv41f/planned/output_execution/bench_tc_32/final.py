from grass.tools import Tools

tools = Tools()

# Calculate slope (degrees) from the elevation raster
tools.r_slope_aspect(
    elevation="elevation",
    slope="bench_steep_slope",
    format="degrees",
    overwrite=True,
)

# Reclassify: slopes greater than 15 degrees become steep areas (1), others NULL.
# Using r.mapcalc instead of r.reclass since r.reclass floors floating point
# inputs, which would misclassify slopes between 15 and 16 degrees.
tools.r_mapcalc(
    expression="bench_steep_bin = if(bench_steep_slope > 15, 1, null())",
)

# Convert the steep areas raster into vector polygons
tools.r_to_vect(
    input="bench_steep_bin",
    output="bench_steep",
    type="area",
    flags="s",
    overwrite=True,
)
