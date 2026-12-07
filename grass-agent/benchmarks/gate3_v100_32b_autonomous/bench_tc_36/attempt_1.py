from grass.tools import Tools
tools = Tools()
import grass.script

# Inspect the elevation raster to get its metadata
describe_raster(map_name="elevation")

# Get the manual card for r.slope.aspect
get_manual_card(module_name="r_slope_aspect")

# Generate the aspect raster from the elevation raster
aspect_raster = "aspect"
tools.r_slope_aspect(elevation="elevation", aspect=aspect_raster)

# Create a raster named bench_north_facing with 1 for north-facing cells (aspect between 315 and 45 degrees) and 0 otherwise
north_facing_raster = "bench_north_facing"
with grass.script.RegionManager():
    tools.r_mapcalc(expression=f"{north_facing_raster} = if(({aspect_raster} >= 315 && {aspect_raster} <= 360) || ({aspect_raster} >= 0 && {aspect_raster} <= 45), 1, 0)")
