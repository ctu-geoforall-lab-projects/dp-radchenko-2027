from grass.tools import Tools
import grass.script as gs
tools = Tools()

with gs.RegionManager():
    tools.g_region(raster="elevation")
    tools.v_buffer(
        raster="boundary_region",
        output="bench_elevation_smoothed",
        size=5,
        overwrite=True
    )
