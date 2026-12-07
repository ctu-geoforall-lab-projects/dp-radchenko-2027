from grass.tools import Tools

tools = Tools()

# Smooth the elevation raster with a 5x5 moving average window.
import grass.script

with grass.script.RegionManager():
    tools.g_region(res=10)
    tools.r_resamp_rst(
        input="elevation",
        ew_res=10,
        ns_res=10,
        elevation="bench_elevation_smoothed",
    )
