from grass.tools import Tools
tools = Tools()

# Inspect the elevation raster
elevation_info = tools.describe_raster(map_name="elevation")
print(elevation_info)

# Calculate flow accumulation and drainage direction
tools.r_watershed(elevation="elevation", accumulation="bench_accumulation", direction="bench_direction")

# Extract stream cells where accumulation exceeds 20
tools.r_mapcalc(expression="bench_streams_raster = if(bench_accumulation > 20, 1, null())")
