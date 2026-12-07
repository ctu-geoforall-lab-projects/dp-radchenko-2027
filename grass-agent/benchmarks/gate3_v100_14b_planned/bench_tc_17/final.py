from grass.tools import Tools
tools = Tools()

# Smooth the elevation raster with a 5x5 moving average window
tools.r_resamp_rst(input="elevation", ew_res=5, ns_res=5, elevation="bench_elevation_smoothed")
