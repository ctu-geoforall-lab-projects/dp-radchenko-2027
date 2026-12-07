from grass.tools import Tools
tools = Tools()

# Step 1: Compute drainage direction using r.watershed
tools.r_watershed(
    elevation="elevation",
    drainage="drainage_direction",
    basin="basin_output",
    threshold=100  # Add threshold parameter
)

# Step 2: Delineate the subwatershed basin draining to the specified outlet
tools.r_water_outlet(
    input="drainage_direction",
    output="bench_basin",
    coordinates="640000,220000"
)
