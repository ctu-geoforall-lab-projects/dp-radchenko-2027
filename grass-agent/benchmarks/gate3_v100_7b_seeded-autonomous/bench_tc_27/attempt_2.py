from grass.tools import Tools
tools = Tools()

# Step 1: Compute drainage direction using r.watershed
tools.r_watershed(elevation="elevation", drainage="drainage", basin="basin", threshold=100)

# Step 2: Delinate the sub-watershed basin using r.water.outlet
tools.r_water_outlet(input="drainage", output="bench_basin", coordinates="640000,220000")
