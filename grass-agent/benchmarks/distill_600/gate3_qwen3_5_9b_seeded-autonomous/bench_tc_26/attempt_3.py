from grass.tools import Tools
import grass.script
tools = Tools()
with grass.script.RegionManager():
    tools.r_watershed(elevation="elevation", accumulation="bench_accumulation", stream="bench_streams_raster", flags="-a")
    tools.r_stream_extract(elevation="elevation", accumulation="bench_accumulation", threshold=20, direction="bench_direction", overwrite=True)
