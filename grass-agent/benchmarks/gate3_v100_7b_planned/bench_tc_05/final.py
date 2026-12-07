from grass.tools import Tools
tools = Tools()

# Step 1: Calculate slope from elevation raster
tools.r_slope_aspect(elevation="elevation", slope="slope", format="degrees", precision="FCELL", zscale=1.0, min_slope=0.0)

# Step 2: Convert slope raster to a contour vector map at 10-meter intervals
tools.r_contour(input="slope", output="bench_slope_contours", step=10.0)

# Step 3: Convert elevation raster to a contour vector map at 10-meter intervals
tools.r_contour(input="elevation", output="bench_contours", step=10.0)
