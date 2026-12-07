from grass.tools import Tools

tools = Tools()

import io

# Calculate slope from the elevation raster (degrees)
tools.r_slope_aspect(
    elevation="elevation",
    slope="bench_steep_slope",
    format="degrees",
)

# Reclassify slopes greater than 15 degrees into "steep"
reclass_rules = io.StringIO("15:*:steep\n")
tools.r_recode(
    input="bench_steep_slope",
    output="bench_steep_tmp",
    rules=reclass_rules,
    title="Steep areas (15+ degrees)",
)

# Convert the steep areas raster to vector polygons
tools.r_to_vect(
    input="bench_steep_tmp",
    output="bench_steep",
    type="area",
)
