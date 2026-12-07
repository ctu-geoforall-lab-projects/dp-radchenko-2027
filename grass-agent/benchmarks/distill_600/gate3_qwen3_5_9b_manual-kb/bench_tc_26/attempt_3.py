from grass.tools import Tools
tools = Tools()
import grass.script

with grass.script.RegionManager():
    tools.g_region(raster="elevation", flags="-p")
    
    flowdir = tools.r_drain(input="elevation", output="bench_flowdir")
    
    accum = tools.r_watershed(elevation=flowdir, output="bench_accumulation", flags="-s")
    
    streams = tools.r_stream_extract(elevation="elevation", accumulation="bench_accumulation", threshold=20, stream_raster="bench_streams_raster")
