from grass.tools import Tools
tools = Tools()
import grass.script

# Convert the hospital points to a raster
with grass.script.RegionManager():
    tools.g_region(vector="hospitals")
    tools.v_to_rast(input="hospitals", type="point", use="value", value=1, output="bench_hospitals_raster")

# Calculate the minimum Euclidean distance from each cell to the nearest hospital
tools.r_grow_distance(input="bench_hospitals_raster", distance="bench_distance")
