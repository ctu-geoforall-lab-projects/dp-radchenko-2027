from grass.tools import Tools
tools = Tools()
import grass.script

# Step 1: Convert hospital points to a raster
# Use value=1 since we are just representing presence of hospitals
tools.v_to_rast(
    input="hospitals",
    output="bench_hospitals_raster",
    type="point",
    use="value",
    value=1
)

# Step 2: Calculate the minimum Euclidean distance from each cell to the nearest hospital
tools.r_grow_distance(
    input="bench_hospitals_raster",
    distance="bench_distance",
    metric="euclidean"
)
