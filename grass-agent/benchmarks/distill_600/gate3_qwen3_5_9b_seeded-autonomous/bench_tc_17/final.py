from grass.tools import Tools
import grass.script as gs
tools = Tools()

with gs.RegionManager():
    tools.g_region(raster="elevation")
    tools.r_neighbors(
        input="elevation",
        output="bench_elevation_smoothed",
        method="average",
        size="5,5",
        overwrite=True
    )
