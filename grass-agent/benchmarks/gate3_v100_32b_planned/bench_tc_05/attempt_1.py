from grass.tools import Tools
tools = Tools()
import grass.script

# Compute slope from the elevation raster
tools.r_slope_aspect(elevation="elevation", slope="bench_slope_contours", format="degrees", zscale=1.0, memory=300)

# Generate 10-meter contour lines from the elevation raster
tools.r_contour(input="elevation", output="bench_contours", step=10.0, cut=2)
