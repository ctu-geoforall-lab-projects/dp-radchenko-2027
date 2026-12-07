from grass.tools import Tools
tools = Tools()

# Read existing elevation raster metadata
elevation_metadata = tools.describe_raster("elevation")
print(elevation_metadata)

# Smooth the elevation raster with a 5x5 moving average window
tools.r_smooth_edgepreserve(input="elevation", output="bench_elevation_smoothed", lambda_=0.1, steps=10, threshold=5)
