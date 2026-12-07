from grass.tools import Tools
import grass.script as gs
tools = Tools()
with gs.RegionManager():
    tools.g_region(raster='elevation')
result_map = tools.v_distance(from="schools", to="hospitals", upload="dist", column="dist", output="bench_schools_distance")
