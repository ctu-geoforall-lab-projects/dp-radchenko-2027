from grass.tools import Tools
tools = Tools()
import grass.script
with grass.script.RegionManager():
    tools.g_region(raster="hospitals")
    tools.v_to_rast(input="hospitals", output="bench_hospitals_raster", layer=1, use="cat")
    tools.r_grow_distance(input="bench_hospitals_raster", metric="euclidean", overwrite="force", distance="bench_distance")
