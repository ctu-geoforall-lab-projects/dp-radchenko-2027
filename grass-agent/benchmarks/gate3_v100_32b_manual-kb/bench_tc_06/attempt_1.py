from grass.tools import Tools
tools = Tools()

# Buffer the stream network by 100 meters and write the vector output
tools.v_buffer(input="streams", output="bench_streams_buffer_100m", distances=100, units="meters")

# Rasterize the buffered stream areas
import grass.script
with grass.script.RegionManager():
    tools.g_region(raster="elevation", res="10m")  # Adjust resolution if necessary
    tools.v_to_rast(input="bench_streams_buffer_100m", output="bench_streams_buffer_raster", use="value", value=1, type="area")
