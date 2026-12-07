from grass.tools import Tools
tools = Tools()

# Smooth the elevation raster with a 5x5 moving average window
tools.r_neighbors(input="elevation", output="bench_elevation_smoothed", method="average", size=5)
