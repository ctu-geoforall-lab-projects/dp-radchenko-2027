from grass.tools import Tools
tools = Tools()

# Convert hospital points to a raster (value 1 at each hospital location)
tools.v_to_rast(input="hospitals", output="bench_hospitals_raster", use="value", value=1)

# Calculate minimum Euclidean distance from each cell to the nearest hospital
tools.r_grow_distance(input="bench_hospitals_raster", distance="bench_distance", metric="euclidean")
