from grass.tools import Tools
import grass.script
tools = Tools()
with grass.script.RegionManager():
    tools.v_to_rast(input="hospitals@PERMANENT", output="bench_hospitals_raster")
    tools.r_grow_distance(input="bench_hospitals_raster", distance="bench_distance", metric="euclidean")
