from grass.tools import Tools
tools = Tools()
import grass.script

# Compute aspect from elevation
tools.r_slope_aspect(elevation="elevation", aspect="aspect", format="degrees")

# Create a raster named bench_north_facing with 1 for north-facing cells (aspect between 315 and 45 degrees) and 0 otherwise
with grass.script.RegionManager():
    tools.r_mapcalc(expression="bench_north_facing = if(aspect >= 315 && aspect <= 360 || aspect >= 0 && aspect <= 45, 1, 0)")
