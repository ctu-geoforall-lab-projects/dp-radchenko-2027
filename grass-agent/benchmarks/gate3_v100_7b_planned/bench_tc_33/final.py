from grass.tools import Tools
tools = Tools()

# Convert hospital points to a raster
hospital_raster = "hospital_raster"
tools.v_to_rast(input="hospitals", output=hospital_raster, use="cat")

# Calculate the minimum Euclidean distance from each cell to the nearest hospital
bench_distance = "bench_distance"
tools.r_grow_distance(input=hospital_raster, distance=bench_distance, metric="euclidean")
