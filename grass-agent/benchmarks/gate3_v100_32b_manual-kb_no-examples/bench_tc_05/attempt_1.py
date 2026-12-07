from grass.tools import Tools
tools = Tools()
import grass.script

# Compute slope and aspect from the elevation raster
tools.r_slope_aspect(elevation="elevation", slope="bench_slope_contours", format="percent")

# Generate 10-meter contour lines
with grass.script.RegionManager():
    tools.g_region(raster="elevation", res=10)
    tools.r_contour(input="elevation", output="bench_contours", step=10)
