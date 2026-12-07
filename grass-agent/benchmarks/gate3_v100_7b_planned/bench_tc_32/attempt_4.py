from grass.tools import Tools
tools = Tools()

# Step 1: Calculate slope from elevation
slope = tools.r_slope_aspect(elevation="elevation", format="degrees")

# Step 2: Reclassify slopes greater than 15 degrees into steep areas
steep_areas = tools.r_reclass(input=slope, output="steep_areas", rules="-", title="Steep Areas", overwrite=True)
with open("steep_areas.rules", "w") as f:
    f.write("1 thru 15 = 1\n")
    f.write("16 thru 90 = NULL\n")
    f.write("* = NULL\n")
tools.r_reclass(input=slope, output=steep_areas, rules="steep_areas.rules", title="Steep Areas", overwrite=True)

# Step 3: Convert the steep areas to vector polygons
steep_polygons = tools.r_to_vect(input=steep_areas, output="steep_polygons", type="area")

# Step 4: Write slope to bench_steep_slope (not required in this step)

# Step 5: Convert the steep polygons to vector polygons (not required in this step)
