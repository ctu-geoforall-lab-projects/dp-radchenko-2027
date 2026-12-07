from grass.tools import Tools
tools = Tools()

tools.r_watershed(
    elevation="elevation",
    accumulation="bench_accumulation",
    drainage="bench_drainage"
)

tools.r_stream_extract(
    elevation="elevation",
    accumulation="bench_accumulation",
    threshold=20,
    stream_raster="bench_streams_raster"
)
