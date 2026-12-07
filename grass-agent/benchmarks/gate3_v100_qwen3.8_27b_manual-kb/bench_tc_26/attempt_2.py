from grass.tools import Tools
tools = Tools()

tools.r_watershed(
    input="elevation",
    accumulation="bench_accumulation",
    direction="bench_direction",
    threshold=20,
    streams="bench_streams_raster"
)
