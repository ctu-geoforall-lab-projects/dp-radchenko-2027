from grass.tools import Tools
tools = Tools()

# Use r.mapcalc to create a new raster with elevation values below or equal to 200 meters set to null
tools.r_mapcalc(expression="bench_elevation_below_200 = if(elevation <= 200, null(), elevation)")
