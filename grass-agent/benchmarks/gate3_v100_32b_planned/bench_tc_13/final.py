from grass.tools import Tools
tools = Tools()

# Step 1: Create a binary raster where elevation is greater than 150 meters
tools.r_mapcalc(expression="binary_elevation = if(elevation > 150, 1, null())")

# Step 2: Use r.null to set null values to 0 (if necessary)
tools.r_null(map="binary_elevation", null=0)

# Step 3: Rename the binary raster to bench_high_elevation
tools.g_rename(raster="binary_elevation,bench_high_elevation")
