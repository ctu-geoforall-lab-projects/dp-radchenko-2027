from grass.tools import Tools
tools = Tools()

# Step 1: Compute drainage direction from elevation using r.watershed
tools.r_watershed(
    elevation="elevation",
    drainage="drainage_dir"
)

# Step 2: Delineate the subwatershed basin draining to the outlet point
tools.r_water_outlet(
    input="drainage_dir",
    coordinates="640000,220000",
    output="bench_basin"
)
