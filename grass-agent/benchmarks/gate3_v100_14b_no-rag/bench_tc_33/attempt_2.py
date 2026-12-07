from grass.tools import Tools
tools = Tools()

# Convert the hospital points to a raster
tools.v_to_rast(
    input="hospitals",
    output="bench_hospitals_raster",
    use="value",
    type="point",
    value="1"
)

# Calculate the minimum Euclidean distance from each cell to the nearest hospital
tools.r_distance(
    input="bench_hospitals_raster",
    output="bench_distance",
    method="euclidean",
    metric="pearson"
)
