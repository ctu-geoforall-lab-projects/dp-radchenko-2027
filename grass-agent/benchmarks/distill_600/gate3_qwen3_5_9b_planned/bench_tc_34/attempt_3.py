from grass.tools import Tools
tools = Tools()
import grass.script
with grass.script.RegionManager():
    tools.g_region(raster="elevation")
    tools.v_rast_stats(map="geology", raster="elevation", column_prefix="bench_geology_elevation", method="average", flags="-c")
