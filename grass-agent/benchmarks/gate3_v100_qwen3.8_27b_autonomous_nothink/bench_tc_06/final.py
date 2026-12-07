from grass.tools import Tools
tools = Tools()

# Step 1: Buffer the stream network (lines) by 100 meters
# The streams vector map has only lines (primitives=8554, points=0, boundaries=0, centroids=0, areas=0)
tools.v_buffer(
    input="streams",
    type="line",
    distance=100,
    output="bench_streams_buffer_100m"
)

# Step 2: Rasterize the buffered areas
# v.to.rast with use="value" and value=1 to assign a constant value of 1 to buffered cells
tools.v_to_rast(
    input="bench_streams_buffer_100m",
    type="area",
    use="value",
    value=1,
    output="bench_streams_buffer_raster"
)
