from grass.tools import Tools
import grass.script
tools = Tools()
with grass.script.RegionManager():
    tools.g_region(raster="lakes")
result_clump = tools.r_clump(input="lakes", output="bench_lake_clumps", title="lake_clumps")
tools.r_to_vect(input=result_clump, output="bench_lake_clump_polygons", type="area")
