from grass.tools import Tools
tools = Tools()

# Calculate slope from elevation
tools.r_slope_aspect(elevation="elevation", slope="bench_steep_slope")

# Reclassify slopes greater than 15 degrees into steep areas
reclass_rules = """
0 thru 15 = 1 "Flat to 15 degrees"
16 thru 90 = 2 "Steep areas"
"""
tools.r_reclass(input="bench_steep_slope", output="bench_steep_reclassified", rules=reclass_rules)

# Convert the steep areas to vector polygons
tools.r_to_vect(input="bench_steep_reclassified", output="bench_steep", type="area")
