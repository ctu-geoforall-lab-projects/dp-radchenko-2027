from grass.tools import Tools
tools = Tools()

# Step 1: Clump the lakes raster
tools.r_clump(input="lakes", output="bench_lake_clumps", threshold=0.01, minsize=1)

# Step 2: Convert the clumped raster to vector polygons
tools.r_to_vect(input="bench_lake_clumps", output="bench_lake_clump_polygons", type="area")
