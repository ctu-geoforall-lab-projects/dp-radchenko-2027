from grass.tools import Tools
tools = Tools()

# Step 1: Calculate slope from elevation
tools.r_slope_aspect(elevation="elevation", slope="slope", format="degrees", precision="FCELL")

# Step 2: Reclassify slopes greater than 15 degrees into steep areas
with open("reclass_rules.txt", "w") as rules_file:
    rules_file.write("15 thru 90 = 1\n* = NULL\n")
tools.r_reclass(input="slope", output="steep_areas", rules="reclass_rules.txt")

# Step 3: Convert the steep areas to vector polygons
tools.r_to_vect(input="steep_areas", output="steep_polygons", type="area")

# Step 4: Write slope to bench_steep_slope
tools.v_to_db(map="boundary_region", columns="slope", option="slope", output="bench_steep_slope", type="point")

# Step 5: Convert the steep polygons to vector polygons
tools.r_to_vect(input="steep_areas", output="bench_steep", type="area")
