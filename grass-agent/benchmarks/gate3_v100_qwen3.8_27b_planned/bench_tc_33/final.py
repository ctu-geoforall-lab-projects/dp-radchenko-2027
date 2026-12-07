from grass.tools import Tools
tools = Tools()

# Step 1: Rasterize hospital points into a binary raster
hospitals_raster = "bench_hospitals_raster"
tools.v_to_rast(
    input="hospitals",
    type="point",
    use="value",
    value=1,
    output=hospitals_raster
)

# Step 2: Calculate minimum Euclidean distance from each cell to the nearest hospital
distance_raster = "bench_distance"
tools.r_grow_distance(
    input=hospitals_raster,
    distance=distance_raster,
    metric="euclidean"
)
