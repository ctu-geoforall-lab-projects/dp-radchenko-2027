from grass.tools import Tools
tools = Tools()

# Clump the lakes raster to identify connected components
tools.r_clump(input="lakes", output="bench_lake_clumps")

# Convert the clump raster to vector polygons
tools.r_to_vect(input="bench_lake_clumps", output="bench_lake_clump_polygons", type="area")
