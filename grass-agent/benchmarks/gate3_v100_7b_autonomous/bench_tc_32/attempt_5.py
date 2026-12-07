from grass.tools import Tools
tools = Tools()

# Calculate slope
tools.r_slope_aspect(elevation="elevation", slope="slope", aspect="aspect", format="degrees")

# Reclassify slopes greater than 15 degrees
reclass_rules = "slope > 15: 1, *: 0"
rules_file = tools.tmpfile("reclass_rules.txt")
with open(rules_file, "w") as f:
    f.write(reclass_rules)
tools.r_recode(input="slope", output="steep_areas", rules=rules_file)

# Convert the reclassified areas to vector polygons
tools.v_to_rast(input="steep_areas", output="steep_areas_rast", use="cat")

# Buffer the raster areas to create vector polygons
tools.v_buffer(input="steep_areas_rast", output="bench_steep", distance="10", type="area")
