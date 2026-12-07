from grass.tools import Tools
tools = Tools()

# Smooth the elevation raster with a 5x5 moving average window
tools.r_smooth_edgepreserve(input="elevation", output="bench_elevation_smoothed", lambda=0.1, steps=10, threshold=5)
