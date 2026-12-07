from grass.tools import Tools
tools = Tools()

# Calculate slope from elevation
tools.r_slope_aspect(elevation="elevation", slope="bench_slope", format="degrees", min_slope=15)

# Reclassify slopes greater than 15 degrees into steep areas
with open('reclass_rules.txt', 'w') as f:
    f.write("15 thru 90 = 1\n* = null")

tools.r_reclass(input="bench_slope", output="bench_steep", rules="reclass_rules.txt")

# Convert steep areas to vector polygons
tools.r_to_vect(input="bench_steep", output="bench_steep", type="area")
