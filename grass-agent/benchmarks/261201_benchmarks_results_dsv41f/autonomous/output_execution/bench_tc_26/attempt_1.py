from grass.tools import Tools

tools = Tools()

tools.r_watershed(
    elevation="elevation",
    accumulation="bench_accumulation",
    drainage="bench_drainage",
)

tools.r_mapcalc(
    expression="bench_streams_raster = if(bench_accumulation > 20, 1, null())"
)
