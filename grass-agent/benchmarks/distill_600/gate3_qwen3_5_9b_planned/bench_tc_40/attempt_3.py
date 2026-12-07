from grass.tools import Tools
import grass.script
tools = Tools()

with grass.script.RegionManager():
    tools.g_region(raster="lakes")
    
    tools.r_clump(input="lakes", output="bench_lake_clumps")
    
    tools.r_to_vect(input="bench_lake_clumps", output="bench_lake_clump_polygons", type="area", flags="-s")
