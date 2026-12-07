from grass.tools import Tools
tools = Tools()

# Inspect the lakes raster
describe_raster(map_name="lakes")

# Get the manual card for r.clump
get_manual_card(module_name="r.clump")

# Get the manual card for r.to.vect
get_manual_card(module_name="r.to.vect")

# Based on inspection and manual cards, proceed with the script

# Clump the lakes raster to identify connected components
tools.r_clump(input="lakes", output="bench_lake_clumps")

# Convert the clump raster to vector polygons
tools.r_to_vect(input="bench_lake_clumps", output="bench_lake_clump_polygons", type="area", layer=1)
