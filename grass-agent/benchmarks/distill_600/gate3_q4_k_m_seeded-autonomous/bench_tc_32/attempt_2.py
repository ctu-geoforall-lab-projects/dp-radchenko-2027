from grass.tools import Tools

tools = Tools()

# Calculate slope from elevation (degrees; default format)
tools.r_slope_aspect(
    elevation="elevation",
    slope="bench_steep_slope",
    flags="a",
)

# Reclassify slopes > 15 degrees into "steep" areas
rules = io.StringIO("15 thru 90 = 1 steep\n")
tools.r_reclass(
    input="bench_steep_slope",
    output="bench_steep",
    rules=rules,
)

# Convert the steep areas to vector polygons (smooth corners)
tools.r_to_vect(
    input="bench_steep",
    output="bench_steep",
    type="area",
    flags="s",
)
