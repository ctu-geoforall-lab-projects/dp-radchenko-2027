from grass.tools import Tools
tools = Tools()

# Convert hospital points to a raster
tools.v_to_rast(input="hospitals", output="bench_hospitals_raster", use="attr", attribute_column="cat", type="point")

# Calculate the minimum Euclidean distance from each cell to the nearest hospital
with grass.script.RegionManager():
    tools.g_region(elevation="elevation")
    tools.r_grow_distance(input="bench_hospitals_raster", distance="bench_distance", metric="euclidean")
