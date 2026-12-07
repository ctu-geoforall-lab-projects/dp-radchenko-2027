from grass.tools import Tools
import io

tools = Tools()

# Compute slope from elevation (degrees)
tools.r_slope_aspect(
    elevation="elevation",
    slope="bench_steep_slope",
    format="degrees",
)

# Reclassify slopes greater than 15 degrees into steep areas (value 1)
recode_rules = io.StringIO("15:*:1\n")
tools.r_recode(
    input="bench_steep_slope",
    output="bench_steep_areas",
    rules=recode_rules,
)

# Convert steep areas to vector polygons
tools.r_to_vect(
    input="bench_steep_areas",
    output="bench_steep",
    type="area",
)
