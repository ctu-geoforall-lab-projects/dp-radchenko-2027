from grass.tools import Tools
tools = Tools()

# Buffer the stream network (line features) by 100 meters
tools.v_buffer(
    input="streams",
    type="line",
    distance=100,
    output="bench_streams_buffer_100m"
)

# Rasterize the buffered areas (the buffer produces area features)
tools.v_to_rast(
    input="bench_streams_buffer_100m",
    type="area",
    use="value",
    value=1,
    output="bench_streams_buffer_raster"
)
