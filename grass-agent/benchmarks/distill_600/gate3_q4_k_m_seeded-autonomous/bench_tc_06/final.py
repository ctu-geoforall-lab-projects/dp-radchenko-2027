from grass.tools import Tools

tools = Tools()

# Buffer the stream network by 100 meters (zones 1 = stream, 2 = buffer)
tools.v_buffer(
    input="streams",
    output="bench_streams_buffer_100m",
    type="line",
    distance=100,
)

# Rasterize the buffered areas into a new raster map
tools.v_to_rast(
    input="bench_streams_buffer_100m",
    output="bench_streams_buffer_raster",
    use="value",
    value=2,
)
