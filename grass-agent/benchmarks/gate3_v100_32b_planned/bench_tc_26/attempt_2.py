from grass.tools import Tools
tools = Tools()
import grass.script

# Set the region to match the resolution and extent of the elevation map
with grass.script.RegionManager():
    tools.g_region(raster="elevation", flags="p")

# Calculate flow direction and accumulation from elevation
tools.r_flow(elevation="elevation", flowaccumulation="bench_accumulation")

# Extract stream cells where accumulation exceeds 20
tools.r_stream_extract(elevation="elevation", accumulation="bench_accumulation", threshold=20, stream_raster="bench_streams_raster")
