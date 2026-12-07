from grass.tools import Tools

tools = Tools()

# Flow accumulation (FCELL) and drainage direction (DCELL) from the elevation raster.
# r.watershed fuses both into a single DCELL map by default, so d is used as output.
tools.r_watershed(
    elevation="elevation",
    accumulation="bench_accumulation",
    drainage="d",
)

# Extract stream cells where accumulation exceeds 20 m^2/flow unit
tools.r_mapcalc(
    expression="bench_streams_raster = if(bench_accumulation > 20, 1, null())"
)
