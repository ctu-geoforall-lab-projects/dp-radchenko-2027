from grass.tools import Tools
tools = Tools()

# Calculate flow accumulation and drainage direction
tools.r_watershed(
    elevation="elevation",
    accumulation="bench_accumulation",
    drainage="drainage_direction",
    threshold=10  # Threshold is set to a reasonable value for initial calculation
)

# Extract stream cells where accumulation exceeds 20
tools.r_stream_extract(
    elevation="elevation",
    accumulation="bench_accumulation",
    stream_raster="bench_streams_raster",
    threshold=20
)
