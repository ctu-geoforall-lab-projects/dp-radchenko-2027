from grass.tools import Tools
tools = Tools()

import grass.script

# Compute slope from the elevation raster
with grass.script.RegionManager():
    tools.g_region(raster="elevation")
    tools.r_slope_aspect(elevation="elevation", slope="bench_slope_contours", format="percent", precision="FCELL")

# Generate 10-meter contour lines
tools.r_contour(input="elevation", output="bench_contours", step=10, cut=2)
