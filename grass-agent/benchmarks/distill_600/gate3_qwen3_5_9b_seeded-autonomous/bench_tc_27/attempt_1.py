from grass.tools import Tools
tools = Tools()

# Step 1: Compute drainage direction from elevation map
tools.r_watershed(elevation="elevation", output="drainage_direction")

# Step 2: Delineate watershed basin to outlet coordinate (640000, 220000)
tools.r_water_outlet(input="drainage_direction", output="bench_basin", coordinates="640000,220000")
