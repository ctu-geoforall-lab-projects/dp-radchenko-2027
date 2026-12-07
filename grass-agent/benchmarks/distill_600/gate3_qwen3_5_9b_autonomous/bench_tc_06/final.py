from grass.tools import Tools
tools = Tools()
import grass.script
tools.v_buffer(input="streams", output="bench_streams_buffer_100m", distance=100, overwrite=True)
with grass.script.RegionManager():
    tools.g_region(raster="elevation")
    tools.v_to_rast(input="bench_streams_buffer_100m", output="bench_streams_buffer_raster", use="cat", type="area", overwrite=True)
