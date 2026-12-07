from grass.tools import Tools

tools = Tools()

# Buffer the stream network (streams) by 100 meters
tools.v_buffer(
    input="streams",
    output="bench_streams_buffer_100m",
    type="line",
    distance=100,
)

# Rasterize the buffered areas using the current computational region
tools.v_to_rast(
    input="bench_streams_buffer_100m",
    use="value",
    value=1,
    output="bench_streams_buffer_raster",
)
