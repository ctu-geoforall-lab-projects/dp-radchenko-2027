from grass.tools import Tools
tools = Tools()

# Step 1: Compute slope from the elevation raster
tools.r_slope_aspect(elevation="elevation", slope="slope_output", aspect="aspect_output", format="degrees")

# Step 2: Generate 10-meter contour lines from the elevation raster
tools.r_contour(input="elevation", output="bench_contours", step=10)
