from grass.tools import Tools
import grass.script

with grass.script.RegionManager():
    tools = Tools()
    tools.g_region(vector="boundary_region")
    tools.v_buffer(input="boundary_region", layer="-1", type="area", distance=50, output="boundary_buffer")
    tools.r_stats_zonal(base="elevation", cover="boundary_buffer", method="average", output="bench_boundary_buffer")
