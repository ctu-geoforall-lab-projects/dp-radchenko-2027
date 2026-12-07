from grass.tools import Tools
tools = Tools()

# Step 1: Compute drainage direction from elevation
drainage_dir = tools.r_watershed(elevation="elevation", drainage="drainage_dir")

# Step 2: Delineate subwatershed basin draining to outlet at 640000,220000
basin = tools.r_water_outlet(input="drainage_dir", output="bench_basin", coordinates="640000,220000")
