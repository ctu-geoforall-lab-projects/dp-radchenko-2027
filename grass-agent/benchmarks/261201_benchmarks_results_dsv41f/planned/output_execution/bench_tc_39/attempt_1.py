from grass.tools import Tools
tools = Tools()

import grass.script

with grass.script.RegionManager():
    tools.g_region(raster="lakes")
    tools.r_to_vect(input="lakes", output="lakes_polygons", type="area")
    tools.v_buffer(input="lakes_polygons", output="bench_lake_buffer", distance=100, units="meters", type="area")
    tools.v_to_rast(input="bench_lake_buffer", output="bench_lake_buffer_raster", use="value", value=1, type="area")
