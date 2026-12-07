from grass.tools import Tools

tools = Tools()

# Flow accumulation (FCELL) and drainage direction (raster) from elevation.
# r.watershed fuses both into a single raster output by default.
tools.r_watershed(
    elevation="elevation",
    accumulation="bench_accumulation",
    drainage="bench_streams_raster",
    overwrite=True,
)

# Extract stream cells where accumulation > 20
tools.r_mapcalc(
    expression="bench_streams_raster = if(bench_accumulation > 20, bench_streams_raster, null())"
)
