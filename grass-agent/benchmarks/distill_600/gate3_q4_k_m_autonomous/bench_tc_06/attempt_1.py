from grass.tools import Tools

tools = Tools()

# Buffer the stream network (streams) by 100 meters.
# streams is a vector line map (v.info -t on the dataset shows "line").
tools.v_buffer(
    input="streams",
    output="bench_streams_buffer_100m",
    type="line",
    distance=100,
)

# Rasterize the buffered areas into a binary mask:
#   1 = buffered area (CELL raster, value = 1)
#   0 = everywhere else
tools.v_to_rast(
    input="bench_streams_buffer_100m",
    output="bench_streams_buffer_raster",
    use="value",
    value=1,
    type="area",
    overwrite=True,
)
