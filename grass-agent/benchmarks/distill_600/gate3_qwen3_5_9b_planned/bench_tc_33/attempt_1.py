from grass.tools import Tools
tools = Tools()
import grass.script
with grass.script.RegionManager():
    tools.v_to_rast(input="hospitals", layer="1", type="point", output="bench_hospitals_raster", value=1)
with grass.script.RegionManager():
    tools.r_grow_distance(input="bench_hospitals_raster", distance="bench_distance", metric="euclidean")
