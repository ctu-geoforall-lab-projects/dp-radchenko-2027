from grass.tools import Tools
tools = Tools()

# Step 1: Calculate slope from elevation
tools.r_slope_aspect(elevation="elevation", slope="bench_steep_slope", format="degrees")

# Step 2: Reclassify slopes greater than 15 degrees into steep areas
reclass_rules = """15 thru 90 = 1 steep areas"""
import io
rules_file = io.StringIO(reclass_rules)
tools.r_reclass(input="bench_steep_slope", output="steep_areas", rules=rules_file)

# Step 3: Convert the steep areas to vector polygons
tools.r_to_vect(input="steep_areas", output="bench_steep", type="area")
