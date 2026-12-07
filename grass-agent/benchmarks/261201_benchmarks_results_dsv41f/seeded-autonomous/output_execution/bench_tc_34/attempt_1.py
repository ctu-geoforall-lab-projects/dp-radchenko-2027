from grass.tools import Tools
import grass.script

tools = Tools()

with grass.script.RegionManager():
    tools.g_region(raster="elevation")
    tools.g_copy(vector="geology,bench_geology_elevation")
    tools.v_rast_stats(
        map="bench_geology_elevation",
        raster="elevation",
        column_prefix="elev",
        method="average",
    )
