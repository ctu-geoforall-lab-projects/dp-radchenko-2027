from grass.tools import Tools

tools = Tools()

# Slope (degrees) from elevation; -a flag keeps current region aligned to
# elevation, avoiding resampling of the 10 m DEM to the current 25 m region.
tools.r_slope_aspect(
    elevation="elevation",
    slope="bench_steep_slope",
    format="degrees",
    flags="a",
)

# Reclassify slopes > 15 degrees into "steep areas"
reclass_rules = io.StringIO("15 thru * = 1 steep\n")
tools.r_reclass(
    input="bench_steep_slope",
    output="bench_steep",
    rules=reclass_rules,
    title="Steep areas (slope > 15 deg)",
)

# Convert the steep areas raster to vector polygons
tools.r_to_vect(
    input="bench_steep",
    output="bench_steep",
    type="area",
)
