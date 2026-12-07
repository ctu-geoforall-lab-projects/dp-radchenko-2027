from grass.tools import Tools
tools = Tools()
import grass.script

# Convert the hospital points to a raster
with grass.script.RegionManager():
    tools.g_region(vector="hospitals", res=100, flags="a")
    tools.v_to_rast(input="hospitals", output="bench_hospitals_raster", use="attr", attribute_column="cat", memory=300)

# Calculate the minimum Euclidean distance from each cell to the nearest hospital
tools.r_grow_distance(input="bench_hospitals_raster", distance="bench_distance", metric="euclidean")
