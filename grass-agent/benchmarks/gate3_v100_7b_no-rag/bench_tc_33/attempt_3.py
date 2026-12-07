from grass.tools import Tools
tools = Tools()

# Convert hospitals points to a raster
with grass.script.RegionManager():
    tools.v_to_rast(input="hospitals", output="bench_hospitals_raster", use="point")

# Calculate the minimum Euclidean distance to the nearest hospital
tools.r_grow_distance(input="bench_hospitals_raster", output="bench_distance", type="vector")
