from grass.tools import Tools
tools = Tools()
import grass.script

with grass.script.RegionManager():
    tools.g_region(raster="elevation")
    
    tools.r_fill_dir(input="elevation", output="bench_elev_filled", direction="bench_flow_direction")
