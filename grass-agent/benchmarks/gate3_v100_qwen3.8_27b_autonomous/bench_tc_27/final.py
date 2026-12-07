from grass.tools import Tools
tools = Tools()

# Step 1: Compute drainage direction from elevation
drainage_map = "drainage_dir"
tools.r_watershed(elevation="elevation", drainage=drainage_map)

# Step 2: Delineate subwatershed basin for outlet at 640000,220000
tools.r_water_outlet(input=drainage_map, output="bench_basin", coordinates="640000,220000")
