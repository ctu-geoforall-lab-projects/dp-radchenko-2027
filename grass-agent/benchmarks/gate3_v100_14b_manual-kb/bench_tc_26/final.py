from grass.tools import Tools
tools = Tools()

# Step 1: Calculate flow accumulation and drainage direction from elevation
tools.r_watershed(
    elevation="elevation",
    accumulation="bench_accumulation",
    drainage="drainage",
    threshold=20
)

# Step 2: Extract stream cells where accumulation exceeds 20
tools.r_stream_extract(
    elevation="elevation",
    accumulation="bench_accumulation",
    threshold=20,
    stream_raster="bench_streams_raster"
)
