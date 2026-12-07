from grass.tools import Tools
tools = Tools

# Inspect the hospitals vector map to understand its structure
describe_vector(map_name="hospitals")

# Convert the hospital points to a raster
# Use describe_vector result to know the attribute to rasterize
# Assuming 'cat' is the attribute column to use
tools.v_to_rast(input="hospitals", output="bench_hospitals_raster", use="cat", label_column="cat", memory="300")

# Calculate the minimum Euclidean distance from each cell to the nearest hospital
# Use r.grow.distance to compute the distance
tools.r_grow_distance(input="bench_hospitals_raster", distance="bench_distance", metric="euclidean", overwrite=True)
