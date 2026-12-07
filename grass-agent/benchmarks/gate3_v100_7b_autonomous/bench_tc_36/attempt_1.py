from grass.tools import Tools
tools = Tools()

# Get manual card for r.aspect to understand the parameters
tools.get_manual_card(module_name="r.aspect")

# Calculate aspect from elevation
tools.r_aspect(elevation="elevation", aspect="aspect")

# Get manual card for r.mapcalc to understand the parameters
tools.get_manual_card(module_name="r.mapcalc")

# Create a raster named bench_north_facing with 1 for north-facing cells (aspect between 315 and 45 degrees) and 0 otherwise
tools.r_mapcalc(expression="bench_north_facing = if(aspect >= 315 || aspect <= 45, 1, 0)")
