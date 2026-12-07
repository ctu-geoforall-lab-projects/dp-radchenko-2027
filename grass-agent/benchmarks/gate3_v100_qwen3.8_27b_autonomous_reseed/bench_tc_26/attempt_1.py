from grass.tools import Tools
tools = Tools()

# Step 1: Compute flow accumulation and drainage direction from the elevation DEM.
tools.r_watershed(
    elevation="elevation",
    accumulation="bench_accumulation",
    drainage="bench_drainage",
)

# Step 2: Extract stream cells where flow accumulation exceeds 20.
tools.r_mapcalc(
    expression="bench_streams_raster = if(bench_accumulation > 20, 1, null())"
)
