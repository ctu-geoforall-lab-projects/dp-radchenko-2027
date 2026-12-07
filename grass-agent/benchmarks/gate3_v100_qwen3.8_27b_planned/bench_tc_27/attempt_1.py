from grass.tools import Tools
tools = Tools()

# Step 1: Generate depressionless elevation and drainage direction from the elevation raster
tools.r_fill_dir(
    input="elevation",
    output="elev_filled",
    direction="flowdir"
)

# Step 2: Delineate the subwatershed basin draining to the outlet at 640000,220000
tools.r_water_outlet(
    input="flowdir",
    output="bench_basin",
    coordinates="640000,220000"
)
