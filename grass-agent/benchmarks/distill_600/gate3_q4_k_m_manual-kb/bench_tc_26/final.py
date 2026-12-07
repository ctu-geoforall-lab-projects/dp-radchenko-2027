from grass.tools import Tools

tools = Tools()

# Flow accumulation (FD8) and drainage direction (D8) from the elevation surface.
# r.watershed uses a least-cost algorithm, so NULL cells in the elevation map are ignored.
tools.r_watershed(
    elevation="elevation",
    accumulation="bench_accumulation",
    drainage="bench_streams_raster",
    threshold=20,
)
