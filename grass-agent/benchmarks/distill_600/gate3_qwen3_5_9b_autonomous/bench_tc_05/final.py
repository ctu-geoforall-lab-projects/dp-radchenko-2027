from grass.tools import Tools
import grass.script

tools = Tools()

# Set computational region to match the elevation raster
with grass.script.RegionManager():
    tools.g_region(raster="elevation")

# Compute slope from elevation raster and write to bench_slope
tools.r_slope_aspect(elevation="elevation", slope="bench_slope", format="degrees")

# Generate 10-meter contour lines from the elevation raster
tools.r_contour(input="elevation", output="bench_contours", step=10)
