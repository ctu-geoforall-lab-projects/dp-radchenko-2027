from grass.tools import Tools
tools = Tools()

# Step 1: Calculate slope from elevation
tools.r_slope_aspect(elevation="elevation", slope="bench_steep_slope")

# Step 2: Reclassify slopes greater than 15 degrees into steep areas
import io
reclass_rules = io.StringIO("""
0 thru 15 = 1 "Moderate"
15 thru 90 = 2 "Steep"
""")
tools.r_reclass(input="bench_steep_slope", output="steep_areas", rules=reclass_rules)

# Step 3: Convert steep areas to vector polygons
tools.r_to_vect(input="steep_areas", output="bench_steep", type="area")
