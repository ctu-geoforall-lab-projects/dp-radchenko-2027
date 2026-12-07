from grass.tools import Tools
tools = Tools()

# Smooth the elevation raster with a 5x5 moving average window
tools.r_mfilter(input="elevation", output="bench_elevation_smoothed", filter="average", size=5)
