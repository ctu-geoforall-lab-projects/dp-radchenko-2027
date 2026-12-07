from grass.tools import Tools
tools = Tools()

# Convert the hospital points to a raster
tools.v_to_rast(input="hospitals", output="bench_hospitals_raster", type="point", use="cat")

# Calculate the minimum Euclidean distance from each cell to the nearest hospital
tools.r_grow_distance(input="bench_hospitals_raster", distance="bench_distance", metric="euclidean")
