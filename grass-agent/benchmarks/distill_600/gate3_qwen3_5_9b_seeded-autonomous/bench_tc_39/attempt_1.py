from grass.tools import Tools
tools = Tools()

import grass.script
with grass.script.RegionManager():
    tools.g_region(raster="lakes")
    
    r_to_vect_output = "bench_lake_buffer_poly"
    tools.r_to_vect(input="lakes", output=r_to_vect_output, type="area")
    
    v_buffer_output = "bench_lake_buffer"
    tools.v_buffer(input=r_to_vect_output, output=v_buffer_output, distances=100)
    
    bench_lake_buffer_raster = "bench_lake_buffer_raster"
    tools.v_to_rast(input=v_buffer_output, layer="1", type="area", use="cat", output=bench_lake_buffer_raster)
