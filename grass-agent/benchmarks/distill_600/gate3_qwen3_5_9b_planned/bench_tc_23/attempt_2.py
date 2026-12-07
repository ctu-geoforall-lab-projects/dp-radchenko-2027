from grass.tools import Tools
import grass.script
tools = Tools()
with grass.script.RegionManager():
    tools.g_region(raster="elevation")
tools.r_fill_dir(input="elevation", output="bench_elev", direction="bench_flow_direction")
