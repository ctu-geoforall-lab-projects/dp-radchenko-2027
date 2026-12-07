from grass.tools import Tools
tools = Tools()

with grass.script.RegionManager():
    tools.g_region(raster="elevation", align="elevation")

tools.v_spline(input="elev_points", output="bench_interpolated_elevation", tension=0.25)
