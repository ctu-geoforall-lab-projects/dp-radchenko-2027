from grass.tools import Tools
import grass.script

tools = Tools()

# Buffer streams by 100 meters
tools.v_buffer(
    input="streams",
    output="bench_streams_buffer_100m",
    distance=100,
)

# Rasterize the buffered stream areas
with grass.script.RegionManager():
    tools.g_region(vector="bench_streams_buffer_100m", res=10)
    tools.v_to_rast(
        input="bench_streams_buffer_100m",
        output="bench_streams_buffer_raster",
        use="value",
        value=1,
    )
