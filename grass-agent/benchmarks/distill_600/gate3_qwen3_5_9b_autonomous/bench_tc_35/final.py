from grass.tools import Tools
import grass.script
tools = Tools()
with grass.script.RegionManager():
    tools.g_region(raster="elevation")
    tools.v_surf_rst(input="elev_points@PERMANENT", layer="1", zcolumn=None, elevation="bench_interpolated_elevation", tension=40., smooth=None, segmax=40, npmin=300)
