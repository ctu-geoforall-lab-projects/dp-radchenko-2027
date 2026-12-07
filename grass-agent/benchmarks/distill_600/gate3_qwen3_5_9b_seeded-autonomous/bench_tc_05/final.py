from grass.tools import Tools
import grass.script
tools = Tools()
with grass.script.RegionManager():
    tools.g_region(raster="elevation", overwrite=True)
    slope_map = "bench_slope"
    aspect_map = "bench_aspect"
    contour_output = "bench_contours"
    slope_result = tools.r_slope_aspect(elevation="elevation", slope=slope_map, aspect=aspect_map, format="degrees")
    tools.r_contour(input=slope_map, output=contour_output, step=10.0)
