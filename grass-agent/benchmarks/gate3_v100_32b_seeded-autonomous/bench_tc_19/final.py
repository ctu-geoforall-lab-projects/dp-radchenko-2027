from grass.tools import Tools
tools = Tools()

# Step 1: Create a temporary raster with values set to null where elevation is greater than 200
tools.r_mapcalc(expression="temp_elevation = if(elevation <= 200, elevation, null())")

# Step 2: Use r.null to ensure the null values are properly set in the new raster
tools.r_null(map="temp_elevation", null=None)

# Step 3: Rename the temporary raster to the final output name
tools.g_rename(raster="temp_elevation,bench_elevation_below_200")
