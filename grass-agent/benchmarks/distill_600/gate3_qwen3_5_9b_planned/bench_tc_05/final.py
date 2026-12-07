from grass.tools import Tools
tools = Tools()
input_raster = "elevation"
slope_output = "bench_slope_contours"
contour_output = "bench_contours"
contour_step = 10.0

tools.r_slope_aspect(elevation=input_raster, slope=slope_output)
tools.r_contour(input=input_raster, output=contour_output, step=contour_step)
