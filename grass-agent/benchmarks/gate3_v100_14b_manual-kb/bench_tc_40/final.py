from grass.tools import Tools
tools = Tools()

# Step 1: Identify connected components of the lakes raster
tools.r_clump(input="lakes", output="bench_lake_clumps", title="Lakes Clumps")

# Step 2: Convert the clumps raster to vector polygons
tools.r_to_vect(input="bench_lake_clumps", output="bench_lake_clump_polygons", type="area")
