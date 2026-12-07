from grass.tools import Tools
tools = Tools()
import grass.script

# Step 1: Rasterize the stream network
with grass.script.RegionManager():
    tools.g_region(raster="elevation")
    tools.v_to_rast(input="streams", type="line", use="value", value=1, output="streams_raster")

# Step 2: Buffer the stream network by 100 meters
tools.r_buffer(input="streams_raster", output="bench_streams_buffer_raster", distances=100)
