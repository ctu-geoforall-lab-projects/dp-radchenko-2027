from grass.tools import Tools
tools = Tools()

# Inspect the geology vector and elevation raster
geology_info = tools.describe_vector(map_name="geology")
elevation_info = tools.describe_raster(map_name="elevation")

# Get the manual card for v.rast.stats
v_rast_stats_manual = tools.get_manual_card(module_name="v_rast.stats")

# Calculate the mean elevation for each geology polygon
tools.v_rast_stats(map="geology", raster="elevation", method="mean", column_prefix="elev")

# Save the result to a new vector map
tools.v_copy(input="geology", output="bench_geology_elevation")
