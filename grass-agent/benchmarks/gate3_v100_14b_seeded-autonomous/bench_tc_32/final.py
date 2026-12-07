from grass.tools import Tools
from io import StringIO
tools = Tools()

# Step 1: Calculate slope from elevation
tools.r_slope_aspect(elevation="elevation", slope="bench_slope")

# Step 2: Reclassify slopes greater than 15 degrees into steep areas
rules = StringIO("15.0 thru 90.0 = 1 'Steep'")
tools.r_reclass(input="bench_slope", output="bench_steep_slope", rules=rules)

# Step 3: Convert the steep areas to vector polygons
tools.r_to_vect(input="bench_steep_slope", output="bench_steep", type="area", column="value")
