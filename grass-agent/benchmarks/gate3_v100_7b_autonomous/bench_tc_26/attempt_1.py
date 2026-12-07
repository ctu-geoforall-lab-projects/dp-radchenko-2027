from grass.tools import Tools
tools = Tools()

# Step 1: Calculate flow accumulation
tools.r_watershed(elevation="elevation", accumulation="bench_accumulation", threshold="20")

# Step 2: Calculate drainage direction
tools.r_flowdir(accumulation="bench_accumulation", direction="bench_direction")

# Step 3: Extract stream cells where accumulation exceeds 20
tools.r_streams(basins="basins", elevation="elevation", accumulation="bench_accumulation", threshold="20", stream_rast="bench_streams_raster", start_points="streams")
