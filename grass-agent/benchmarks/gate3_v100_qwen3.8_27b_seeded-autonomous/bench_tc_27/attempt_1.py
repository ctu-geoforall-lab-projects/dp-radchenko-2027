from grass.tools import Tools
tools = Tools()

# Step 1: Compute drainage direction map from the elevation surface
tools.r_watershed(
    elevation="elevation",
    drainage="drain_dir"
)

# Step 2: Delineate the subwatershed basin draining to the outlet point
tools.r_water_outlet(
    input="drain_dir",
    coordinates="640000,220000",
    output="bench_basin"
)
