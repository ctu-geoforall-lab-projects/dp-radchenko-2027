from grass.tools import Tools
tools = Tools()

import grass.script

with grass.script.RegionManager():
    tools.g_region(raster="lakes")
    tools.r_clump(input="lakes", output="bench_lake_clumps")
    tools.r_to_vect(
        input="bench_lake_clumps",
        output="bench_lake_clump_polygons",
        type="area",
        column="value",
    )
