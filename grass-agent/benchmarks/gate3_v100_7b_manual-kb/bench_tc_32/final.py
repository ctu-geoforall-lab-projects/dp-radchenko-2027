from grass.tools import Tools
tools = Tools()

# Calculate slope from elevation
tools.r_slope_aspect(elevation="elevation", slope="bench_slope", format="degrees")

# Reclassify slopes greater than 15 degrees
with open("reclass_rules.txt", "w") as f:
    f.write("""
    0 thru 15 = 0
    * = 1
    """)
tools.r_reclass(input="bench_slope", output="steep_areas", rules="reclass_rules.txt")

# Convert steep areas to vector polygons
tools.r_to_vect(input="steep_areas", output="bench_steep", type="area")
