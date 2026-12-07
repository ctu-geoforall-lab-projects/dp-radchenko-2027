from grass.tools import Tools
tools = Tools()

# Calculate flow accumulation and drainage direction from elevation
tools.r_watershed(
    elevation="elevation",
    accumulation="bench_accumulation",
    drainage="drainage_direction",
    threshold=20
)

# Extract stream cells where accumulation exceeds 20
tools.r_mapcalc(
    expression="bench_streams_raster = if(bench_accumulation > 20, 1, null())"
)
