from grass.tools import Tools
tools = Tools()
import grass.script

with grass.script.RegionManager():
    tools.g_region(map="elevation", flags="-p")
    
    tools.r_slope_aspect(input="elevation", output="bench_flowdir")
    
    accum = tools.r_watershed(elevation="bench_flowdir", flow="bench_accumulation", flags="-s")
    
    streams = tools.v_extract(raster="bench_accumulation", threshold=20, input="bench_streams_raster", upload="categories")
