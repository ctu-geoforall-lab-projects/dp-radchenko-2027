from grass.tools import Tools
tools = Tools()

# Convert hospital points to a raster
tools.v_to_rast(input="hospitals", output="bench_hospitals_raster", use="point", layer=1)

# Calculate the minimum Euclidean distance from each cell to the nearest hospital
with grass.script.RegionManager():
    tools.v_distance(from_="hospitals", to="boundary_region", upload="cat", output="bench_distance")
