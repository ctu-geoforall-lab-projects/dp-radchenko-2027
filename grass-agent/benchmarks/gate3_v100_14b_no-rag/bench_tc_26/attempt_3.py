from grass.tools import Tools
tools = Tools()

# Calculate flow accumulation and drainage direction
tools.r_watershed(elevation="elevation", accumulation="bench_accumulation", direction="direction")

# Extract stream cells where accumulation exceeds 20
tools.r_threshold(input="bench_accumulation", output="bench_streams_raster", min="20")
