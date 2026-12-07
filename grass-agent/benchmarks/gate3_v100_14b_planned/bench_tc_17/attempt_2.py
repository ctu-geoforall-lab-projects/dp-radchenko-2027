from grass.tools import Tools
tools = Tools()

# Ensure the computational region matches the input map's resolution
import grass.script
with grass.script.RegionManager():
    tools.g_region(raster="elevation")

# Smooth the elevation raster with a 5x5 moving average window
tools.r_resamp_rst(input="elevation", ew_res=5, ns_res=5, elevation="bench_elevation_smoothed")
