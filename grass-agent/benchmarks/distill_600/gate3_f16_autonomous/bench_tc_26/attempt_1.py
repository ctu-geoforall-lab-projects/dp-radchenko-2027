from grass.tools import Tools

tools = Tools()

# Flow accumulation (FCELL raster) and drainage direction (raster) from elevation
tools.r_watershed(
    elevation="elevation",
    accumulation="bench_accumulation",
    drainage="bench_drainage",
)

# Extract stream cells where accumulation exceeds 20 m^2/yr
tools.r_mapcalc(
    expression="bench_streams_raster = if(bench_accumulation > 20, 1, null())"
)
