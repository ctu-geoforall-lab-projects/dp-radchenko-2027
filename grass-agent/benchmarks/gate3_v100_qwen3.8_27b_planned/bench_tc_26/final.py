from grass.tools import Tools
tools = Tools()

# Step 1: Calculate flow accumulation and drainage direction from elevation
accumulation_raster = "bench_accumulation"
drainage_raster = "bench_drainage"

tools.r_watershed(
    elevation="elevation",
    accumulation=accumulation_raster,
    drainage=drainage_raster
)

# Step 2: Extract stream cells where accumulation exceeds 20
stream_raster = "bench_streams_raster"

tools.r_mapcalc(
    expression=f"{stream_raster} = if({accumulation_raster} > 20, 1, null())"
)
