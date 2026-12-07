from grass.tools import Tools
import grass.script
tools = Tools()
with grass.script.RegionManager():
    tools.g_region(vector="elevation", flags="p")
    tools.v_to_rast(input="hospitals", output="bench_hospitals_raster", use="all")
    tools.r_distance(map1="bench_hospitals_raster", output="bench_distance")
