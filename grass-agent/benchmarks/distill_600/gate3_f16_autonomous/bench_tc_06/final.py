from grass.tools import Tools

tools = Tools()

# Buffer the stream network (streams) by 100 meters.
# streams is a vector line map; v.buffer fuses overlapping buffers by default.
tools.v_buffer(
    input="streams",
    type="line",
    distance=100,
    output="bench_streams_buffer_100m",
)

# Rasterize the buffered areas using the landuse raster's projection/extent/resolution.
import grass.script

with grass.script.RegionManager():
    tools.g_region(raster="landuse")
    tools.v_to_rast(
        input="bench_streams_buffer_100m",
        use="value",
        value=1,
        output="bench_streams_buffer_raster",
    )
