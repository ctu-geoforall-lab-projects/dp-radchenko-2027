from grass.tools import Tools
tools = Tools()

# Calculate slope from elevation
tools.r_slope_aspect(elevation="elevation", slope="bench_steep_slope")

# Reclassify slopes greater than 15 degrees into steep areas
tools.r_reclass(input="bench_steep_slope", output="steep_areas", rules="0.27 1\n99999 0", separator=" ")

# Convert the steep areas to vector polygons
tools.r_to_vect(input="steep_areas", output="bench_steep", type="area")
