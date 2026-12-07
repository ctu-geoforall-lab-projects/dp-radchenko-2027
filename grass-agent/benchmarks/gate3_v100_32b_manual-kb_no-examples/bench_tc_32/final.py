from grass.tools import Tools
tools = Tools()

# Step 1: Calculate slope
tools.r_slope_aspect(elevation="elevation", slope="bench_steep_slope", format="degrees", zscale=1.0, memory=300)

# Step 2: Reclassify slopes greater than 15 degrees
import io
reclass_rules = """0 thru 15 = 0
15.1 thru 90 = 1
* = NULL"""
tools.r_reclass(input="bench_steep_slope", output="steep_areas", rules=io.StringIO(reclass_rules))

# Step 3: Convert steep areas to vector polygons
import grass.script
with grass.script.RegionManager():
    tools.g_region(raster="steep_areas")
    tools.r_to_vect(input="steep_areas", output="bench_steep", type="area", column="value")
