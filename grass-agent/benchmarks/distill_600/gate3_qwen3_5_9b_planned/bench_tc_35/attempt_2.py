from grass.tools import Tools
import grass.script
tools = Tools()
with grass.script.RegionManager():
    tools.g_region(rast="elevation")
    tools.v_surf_rst(input="elev_points", elevation="bench_interpolated_elevation")
