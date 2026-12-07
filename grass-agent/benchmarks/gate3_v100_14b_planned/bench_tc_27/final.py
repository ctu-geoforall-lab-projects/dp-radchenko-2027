from grass.tools import Tools
tools = Tools()

# Step 1: Compute drainage direction
tools.r_watershed(
    elevation="elevation",
    drainage="drainage_direction",
    threshold=10000
)

# Step 2: Delineate the subwatershed basin draining to the outlet coordinate
tools.r_water_outlet(
    input="drainage_direction",
    output="bench_basin",
    coordinates="640000,220000"
)
