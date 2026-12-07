from grass.tools import Tools
tools = Tools()
import grass.script

# Convert hospital points to a raster map -> bench_hospitals_raster
with grass.script.RegionManager():
    tools.v_to_rast(input="hospitals", layer="1", type="point", output="bench_hospitals_raster", value=1)

# Calculate minimum Euclidean distance from cells to nearest hospital -> bench_distance
with grass.script.RegionManager():
    tools.r_grow_distance(input="bench_hospitals_raster", distance="bench_distance", metric="euclidean")
