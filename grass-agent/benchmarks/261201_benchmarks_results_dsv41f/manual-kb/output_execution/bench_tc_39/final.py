from grass.tools import Tools
tools = Tools()

import grass.script

with grass.script.RegionManager():
    tools.g_region(raster="lakes")
    tools.r_to_vect(input="lakes", output="bench_lakes_polygons", type="area", overwrite=True)
    tools.v_buffer(input="bench_lakes_polygons", output="bench_lake_buffer", type="area", distance=100, overwrite=True)
    tools.v_to_rast(input="bench_lake_buffer", output="bench_lake_buffer_raster", type="area", use="value", value=1, overwrite=True)
