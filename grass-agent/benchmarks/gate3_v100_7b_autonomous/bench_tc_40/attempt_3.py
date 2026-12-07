from grass.tools import Tools
tools = Tools()

# Create connected components of the lakes raster
tools.r_clump(input="lakes", output="bench_lake_clumps")

# Convert the connected component raster to vector polygons
tools.v_rast_to_vect(input="bench_lake_clumps", output="bench_lake_clump_polygons", type="area")
