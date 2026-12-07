from grass.tools import Tools
tools = Tools()

# Calculate slope from elevation
tools.r_slope_aspect(elevation="elevation", slope="slope", format="percent")

# Reclassify slopes greater than 15 degrees into steep areas
tools.r_mapcalc(expression="steep_slope = if(slope > 15, 1, null())")

# Convert steep areas to vector polygons
tools.r_to_vect(input="steep_slope", output="steep_polygons", type="area")

# Write slope to bench_steep_slope and steep polygons to bench_steep
tools.g_rename(name="slope", new="bench_steep_slope")
tools.g_rename(name="steep_polygons", new="bench_steep")
