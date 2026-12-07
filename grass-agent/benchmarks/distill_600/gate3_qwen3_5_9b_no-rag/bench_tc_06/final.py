from grass.tools import Tools
import grass.script

tools = Tools()

bench_streams_buffer_100m = tools.v_buffer(input="streams", distance=100, join="input", option="", output="bench_streams_buffer_100m")

with grass.script.RegionManager():
    bench_streams_buffer_raster = tools.rast_from_vector(input="bench_streams_buffer_100m", type="rasterize", use="value", overwrite=True)
