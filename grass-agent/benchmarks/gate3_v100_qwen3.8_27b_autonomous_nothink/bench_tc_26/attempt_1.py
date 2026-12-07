from grass.tools import Tools
tools = Tools()

# Step 1: Calculate flow accumulation and drainage direction
tools.r_watershed(
    elevation="elevation",
    accumulation="bench_accumulation",
    drainage="bench_drainage",
    threshold=20
)

# Step 2: Extract stream cells where accumulation exceeds 20
tools.r_mapcalc(expression="bench_streams_raster = if(bench_accumulation > 20, 1, null())")
