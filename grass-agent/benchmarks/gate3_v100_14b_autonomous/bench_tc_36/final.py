from grass.tools import Tools
tools = Tools()

# Inspect the elevation raster
elevation_info = tools.describe_raster(map_name="elevation")

# Get the ManualCard for r_slope_aspect to compute aspect from elevation
slope_aspect_card = tools.get_manual_card(module_name="r_slope_aspect")

# Get the ManualCard for r.recode to reclassify aspect values
recode_card = tools.get_manual_card(module_name="r.recode")

# Compute aspect from elevation
tools.r_slope_aspect(elevation="elevation", aspect="aspect")

# Reclassify aspect to create bench_north_facing raster
tools.r_recode(input="aspect", output="bench_north_facing", rules="315.00:45.00:1\n*:*:0")
