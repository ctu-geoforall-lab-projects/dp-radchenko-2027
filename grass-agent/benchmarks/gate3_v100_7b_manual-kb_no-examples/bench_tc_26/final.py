from grass.tools import Tools
tools = Tools()

# Calculate flow accumulation and drainage direction
with grass.script.RegionManager():
    tools.r_flow(elevation="elevation", flowaccumulation="bench_accumulation", flowline="flowline_raster")
    tools.r_flow(elevation="elevation", flowdirection="flowdirection_raster")

# Extract stream cells where accumulation exceeds 20
tools.r_stream_extract(elevation="elevation", accumulation="bench_accumulation", threshold=20, stream_raster="bench_streams_raster")
