from grass.tools import Tools
tools = Tools()

# Buffer the stream network by 100 m (streams is a line vector map)
tools.v_buffer(
    input="streams",
    output="bench_streams_buffer_100m",
    type="line",
    distance=100,
)

# Rasterize the buffered areas (polygons) within the current computational region
tools.v_to_rast(
    input="bench_streams_buffer_100m",
    type="area",
    output="bench_streams_buffer_raster",
    use="value",
    value=1,
)
