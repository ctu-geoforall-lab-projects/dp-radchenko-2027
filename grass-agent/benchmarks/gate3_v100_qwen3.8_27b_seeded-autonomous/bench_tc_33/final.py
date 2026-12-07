from grass.tools import Tools
tools = Tools()

# Step 1: Convert hospital points to a raster using category values
tools.v_to_rast(input="hospitals", output="bench_hospitals_raster", use="cat")

# Step 2: Calculate minimum Euclidean distance from each cell to the nearest hospital
tools.r_grow_distance(input="bench_hospitals_raster", distance="bench_distance", metric="euclidean")
