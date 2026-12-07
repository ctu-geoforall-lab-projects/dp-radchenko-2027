from grass.tools import Tools
tools = Tools()

# Step 1: Filter elevation values below or equal to 200 meters
elevation_filtered = "elevation_filtered"
tools.r_null(map="elevation", setnull=200)

# Step 2: Create the final raster with elevation values below or equal to 200 meters
bench_elevation_below_200 = "bench_elevation_below_200"
tools.r_to_rast3elev(input=elevation_filtered, elevation="elevation", output=bench_elevation_below_200, lower=0, upper=None)
