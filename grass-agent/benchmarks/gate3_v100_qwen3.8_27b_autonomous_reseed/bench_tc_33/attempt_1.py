from grass.tools import Tools
tools = Tools()

# Step 1: Convert hospital points to a raster (each hospital point cell = 1)
tools.v_to_rast(
    input="hospitals",
    type="point",
    use="value",
    value=1,
    output="bench_hospitals_raster"
)

# Step 2: Calculate minimum Euclidean distance from each cell to the nearest hospital
tools.r_grow_distance(
    input="bench_hospitals_raster",
    distance="bench_distance",
    metric="euclidean"
)
