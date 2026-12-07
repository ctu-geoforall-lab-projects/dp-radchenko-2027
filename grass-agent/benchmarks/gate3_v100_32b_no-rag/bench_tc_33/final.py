from grass.tools import Tools
tools = Tools()
import grass.script

# Convert the hospital points to a raster
with grass.script.RegionManager():
    tools.g_region(vector="hospitals", res=10, flags="a")
    hospitals_raster = "bench_hospitals_raster"
    tools.v_to_rast(input="hospitals", output=hospitals_raster, use="cat", type="point", label_column="cat")

# Calculate the minimum Euclidean distance from each cell to the nearest hospital
distance_raster = "bench_distance"
tools.r_grow_distance(input=hospitals_raster, distance=distance_raster, metric="euclidean")
