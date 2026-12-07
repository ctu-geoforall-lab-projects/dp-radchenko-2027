from grass.tools import Tools
tools = Tools()

# Step 1: Create a binary raster where elevation is greater than 150 meters
tools.r_mapcalc(expression="temp_elevation = if(elevation > 150, 1, null())")

# Step 2: Ensure the raster has a NULL-value bitmap file
tools.r_null(map="temp_elevation", flags="c")

# Step 3: Rename the temporary raster to the final output name
tools.g_rename(raster=["temp_elevation", "bench_high_elevation"])
