from grass.tools import Tools
tools = Tools()
import grass.script

# Convert hospital points to raster, specifying required 'use' and 'value' parameters
# The original attempt failed because it omitted the 'use' parameter.
with grass.script.RegionManager():
    tools.v_to_rast(input="hospitals", layer="1", type="point", output="bench_hospitals_raster", use="value", value=1)

# Calculate minimum Euclidean distance from cells to nearest hospital
# Using r.grow.distance to generate the distance surface
with grass.script.RegionManager():
    tools.r_grow_distance(input="bench_hospitals_raster", output="bench_distance", metric="euclidean")
