from grass.tools import Tools
tools = Tools()

# Convert hospitals vector to raster
tools.v_to_rast(input="hospitals", output="bench_hospitals_raster", type="point", use="value")

# Calculate the minimum Euclidean distance from each cell to the nearest hospital
tools.r_grow_distance(input="bench_hospitals_raster", distance="bench_distance", metric="euclidean")
