from grass.tools import Tools
tools = Tools()
import grass.script

with grass.script.RegionManager():
    tools.g_region(vector="elev_points")
    tools.v_surf_rst(input="elev_points", zcolumn="elevation", elevation="bench_interpolated_elevation", tension=40.0, smooth=0.1, overwrite=True)
