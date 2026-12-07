from grass.tools import Tools
tools = Tools()
import grass.script

# Compute slope and aspect from elevation
aspect_output = "aspect_map"
tools.r_slope_aspect(elevation="elevation", aspect=aspect_output, format="degrees")

# Create a raster named bench_north_facing with 1 for north-facing cells (aspect between 315 and 45 degrees) and 0 otherwise
with grass.script.RegionManager():
    tools.g_region(raster="aspect_map")
    tools.r_mapcalc(expression="bench_north_facing = if(aspect_map >= 315 && aspect_map <= 360, 1, if(aspect_map >= 0 && aspect_map <= 45, 1, 0))")
