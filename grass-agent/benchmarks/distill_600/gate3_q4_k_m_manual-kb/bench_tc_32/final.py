from grass.tools import Tools

tools = Tools()

# Slope (degrees) from elevation; overwrite any existing output map
tools.r_slope_aspect(
    elevation="elevation",
    slope="bench_steep_slope",
    format="degrees",
    overwrite=True,
)

# Reclassify slopes > 15 degrees into "steep areas"
rules = io.StringIO("15 thru 90 = 1 steep\n")
tools.r_reclass(
    input="bench_steep_slope",
    output="bench_steep",
    rules=rules,
    title="Steep areas (slope > 15 deg)",
    overwrite=True,
)

# Convert the steep areas raster to vector polygons
tools.r_to_vect(
    input="bench_steep",
    output="bench_steep",
    type="area",
)
