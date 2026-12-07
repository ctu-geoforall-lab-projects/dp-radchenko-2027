from grass.tools import Tools
tools = Tools()

# Calculate slope in degrees
tools.r_slope_aspect(elevation="elevation", slope="bench_steep_slope", format="degrees")

# Reclassify slopes greater than 15 degrees as 1 (steep), others as 0 (not steep)
import io
rules = "0 thru 15 = 0\n15.0000001 thru * = 1"
tools.r_reclass(input="bench_steep_slope", output="steep_areas", rules=io.StringIO(rules))

# Convert reclassified steep areas to vector polygons
tools.r_to_vect(input="steep_areas", output="bench_steep", type="area")
