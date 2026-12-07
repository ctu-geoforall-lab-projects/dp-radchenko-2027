from grass.tools import Tools

tools = Tools()

# Flow accumulation (FD8) from elevation; r.watershed -s uses MFD by default,
# so -s is not strictly necessary but included for explicitness.
tools.r_watershed(
    elevation="elevation",
    accumulation="bench_accumulation",
    drainage="bench_streams_raster",
    flags="s",
)
