from grass.tools import Tools
tools = Tools()
slope_name = "bench_slope"
contour_name = "bench_contours"
tools.r_slope_aspect(elevation="elevation", slope=slope_name, aspect=None, zscale=1.0)
tools.r_contour(input=slope_name, output=contour_name, step=10)
