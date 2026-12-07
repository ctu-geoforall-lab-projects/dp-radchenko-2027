from grass.tools import Tools
tools = Tools()
import grass.script

with grass.script.RegionManager():
    tools.g_region(resolution="30", flags="a")
    tools.v_to_rast(input="boundary_region", type="area", use="value", value=1, output="bench_region_raster")
