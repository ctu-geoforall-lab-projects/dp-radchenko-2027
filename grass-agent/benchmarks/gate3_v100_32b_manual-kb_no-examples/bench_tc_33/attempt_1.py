from grass.tools import Tools
tools = Tools()
import grass.script

# Convert hospitals to raster
with grass.script.RegionManager():
    tools.g_region(vector="hospitals", res=10)
    tools.v_to_rast(input="hospitals", output="bench_hospitals_raster", use="cat")

# Calculate minimum Euclidean distance to the nearest hospital
tools.r_grow_distance(input="bench_hospitals_raster", distance="bench_distance", metric="euclidean")
