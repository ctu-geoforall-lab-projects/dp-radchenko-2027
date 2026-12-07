from grass.tools import Tools
tools = Tools()

import grass.script

# Use r.neighbors to perform a 5x5 moving average smoothing on the elevation raster
with grass.script.RegionManager():
    tools.g_region(raster="elevation", res=5)
    tools.r_neighbors(input="elevation", output="bench_elevation_smoothed", method="average", size=5)
