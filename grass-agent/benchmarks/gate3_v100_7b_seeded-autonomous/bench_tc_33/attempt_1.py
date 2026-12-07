from grass.tools import Tools
tools = Tools()

# Convert hospital points to a raster
with grass.script.RegionManager():
    tools.v_to_rast(input="hospitals", output="bench_hospitals_raster", use="cat", overwrite=True)

# Calculate the minimum Euclidean distance from each cell to the nearest hospital
tools.r_grow_distance(input="bench_hospitals_raster", distance="bench_distance", metric="euclidean", overwrite=True)
