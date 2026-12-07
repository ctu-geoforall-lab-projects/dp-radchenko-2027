from grass.tools import Tools
tools = Tools()

# Step 1: Calculate flow accumulation and drainage direction from elevation
tools.r_watershed(
    elevation="elevation",
    accumulation="bench_accumulation",
    drainage="bench_drainage"
)

# Step 2: Extract stream cells where accumulation exceeds 20
tools.r_mapcalc(
    expression="bench_streams_raster = if(bench_accumulation > 20, bench_accumulation, null())"
)
