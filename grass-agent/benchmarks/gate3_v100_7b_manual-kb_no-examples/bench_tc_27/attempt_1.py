from grass.tools import Tools
tools = Tools()

# Step 1: Calculate drainage direction using r.watershed
tools.r_watershed(elevation="elevation", drainage="drainage_direction")

# Step 2: Generate subwatershed basin using r.water.outlet
tools.r_water_outlet(input="drainage_direction", coordinates="640000,220000", output="bench_basin")
