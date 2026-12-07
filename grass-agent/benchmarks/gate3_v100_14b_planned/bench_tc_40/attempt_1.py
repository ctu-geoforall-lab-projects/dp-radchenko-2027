from grass.tools import Tools
tools = Tools()

# Step 1: Identify connected components in the lakes raster
tools.r_clump(input="lakes", output="bench_lake_clumps", minsize=1)

# Step 2: Convert the raster of connected components to vector polygons
tools.r_to_vect(input="bench_lake_clumps", output="bench_lake_clump_polygons", type="area")
