from grass.tools import Tools
tools = Tools()

# Inspect the lakes raster to understand its storage data type and other properties
tools.describe_raster(map_name="lakes")

# Create connected components of the lakes raster
tools.r_cluster(input="lakes", output="bench_lake_clumps")

# Convert the connected component raster to vector polygons
tools.v_rast_to_vect(input="bench_lake_clumps", output="bench_lake_clump_polygons", type="area")
