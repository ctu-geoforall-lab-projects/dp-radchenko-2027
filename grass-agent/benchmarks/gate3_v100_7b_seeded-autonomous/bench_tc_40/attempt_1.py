from grass.tools import Tools
tools = Tools()

# Step 1: Clump the lakes raster to identify connected components
tools.r_clump(input="lakes", output="bench_lake_clumps", minsize=1, flags="d")

# Step 2: Convert the clumped raster to a vector map
tools.r_to_vect(input="bench_lake_clumps", output="bench_lake_clump_polygons", type="area")
