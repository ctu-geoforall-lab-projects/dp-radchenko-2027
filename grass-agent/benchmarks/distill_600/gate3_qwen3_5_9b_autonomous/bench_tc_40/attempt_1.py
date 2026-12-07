from grass.tools import Tools
import grass.script

tools = Tools()

with grass.script.RegionManager():
    tools.g_region(raster="lakes")

    clump_raster_name = "bench_lake_clumps"
    clump_vector_name = "bench_lake_clump_polygons"

    tools.r_clump(input="lakes", output=clump_raster_name)

    tools.r_to_vect(input=clump_raster_name, output=clump_vector_name, type="area")
