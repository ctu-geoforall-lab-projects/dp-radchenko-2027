from grass.tools import Tools
tools = Tools()

# Calculate flow accumulation and drainage direction
with grass.script.RegionManager():
    tools.r_drain(input="elevation", output="flowdirection_raster", flags="c")

# Extract stream cells where accumulation exceeds 20
tools.r_stream_extract(elevation="elevation", threshold=20, stream_raster="bench_streams_raster")

# Calculate flow accumulation
tools.r_flow(input="elevation", direction="flowdirection_raster", output="bench_accumulation")
