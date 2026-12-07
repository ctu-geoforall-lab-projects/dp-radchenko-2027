from grass.tools import Tools
import grass.script
tools = Tools()
with grass.script.RegionManager():
    tools.g_region(raster="elevation")
    tools.v_viewshed(input='elev_points', viewshed='bench_viewshed', from_x='635000', from_y='216500', nrows=1, ncols=1)
