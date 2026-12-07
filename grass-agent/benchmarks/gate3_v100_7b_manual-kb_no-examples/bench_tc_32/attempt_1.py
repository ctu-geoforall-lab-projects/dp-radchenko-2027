from grass.tools import Tools
tools = Tools()

# Calculate slope from elevation
tools.r_slope_aspect(elevation="elevation", slope="bench_steep_slope", format="degrees", min_slope=15.0)

# Reclassify slopes greater than 15 degrees into steep areas
reclass_rules = """
>15 NULL
* = 1
end
"""
with open("reclass_rules.txt", "w") as f:
    f.write(reclass_rules)
tools.r_reclass(input="bench_steep_slope", output="steep_areas", rules="reclass_rules.txt")

# Convert the steep areas to vector polygons
tools.r_to_vect(input="steep_areas", output="bench_steep", type="area")
