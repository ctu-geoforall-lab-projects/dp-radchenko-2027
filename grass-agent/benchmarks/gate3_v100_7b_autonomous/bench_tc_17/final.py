from grass.tools import Tools
tools = Tools()

# Smooth the elevation raster with a 5x5 moving average window and write the result to bench_elevation_smoothed
tools.r_neighbors(input="elevation", output="bench_elevation_smoothed", method="average", size=5)
