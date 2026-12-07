from grass.tools import Tools

tools = Tools()

# Extract streams from the elevation surface (MFD, FD8) with a threshold of 250 cells.
# The -s flag skips thinning, producing continuous stream segments without gaps.
tools.r_stream_extract(
    elevation="elevation",
    threshold=250,
    stream_raster="stream_buffer_100m_tmp",
    stream_vector="bench_streams_buffer_100m",
    flags="s",
)

# Buffer the stream network by 100 meters (buffer fuses overlapping geometries).
tools.v_buffer(
    input="bench_streams_buffer_100m",
    output="stream_buffer_100m_tmp_buf",
    type="line",
    distance=100,
)

# Rasterize the buffered areas using the elevation surface as base.
tools.v_to_rast(
    input="stream_buffer_100m_tmp_buf",
    use="value",
    value=1,
    output="bench_streams_buffer_raster",
    input_raster="elevation",
)
