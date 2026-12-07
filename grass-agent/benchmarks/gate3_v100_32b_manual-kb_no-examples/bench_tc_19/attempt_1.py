from grass.tools import Tools
tools = Tools()

# Create a raster named bench_elevation_below_200 containing elevation values only where elevation is at most 200 meters and null elsewhere.
tools.r_mapcalc(expression="bench_elevation_below_200 = if(elevation <= 200, elevation, null())")

# Set null values explicitly
tools.r_null(map="bench_elevation_below_200", setnull="null")
