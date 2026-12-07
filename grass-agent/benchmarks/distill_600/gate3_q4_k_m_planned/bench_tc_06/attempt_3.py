from grass.tools import Tools
tools = Tools()

# Buffer the stream network by 100 meters (zones 0-100)
tools.r_buffer(
    input="streams",
    output="bench_streams_buffer_100m",
    distances=100,
    units="meters",
)

# Rasterize the buffered areas into a raster map
tools.v_to_rast(
    input="streams",
    type="area",
    use="value",
    value=1,
    output="bench_streams_buffer_raster",
)
