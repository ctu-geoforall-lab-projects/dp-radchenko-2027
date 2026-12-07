from grass.tools import Tools
tools = Tools()

# Calculate slope from elevation
tools.r_slope_aspect(elevation="elevation", slope="slope")

# Reclassify slopes greater than 15 degrees into steep areas
tools.r_reclass(input="slope", output="steep_areas", rules="-1 15 0 15 9999 1")

# Convert the steep areas to vector polygons
tools.r_to_v(in_="steep_areas", out="steep")
