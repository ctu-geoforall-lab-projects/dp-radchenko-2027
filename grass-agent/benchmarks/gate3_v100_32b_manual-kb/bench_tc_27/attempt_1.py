from grass.tools import Tools
tools = Tools()
import grass.script

# Step 1: Compute drainage direction using r.watershed
with grass.script.RegionManager():
    tools.g_region(raster="elevation")
    tools.r_watershed(elevation="elevation", drainage="drainage_direction", memory=1000)

# Step 2: Delineate the subwatershed basin using r.water.outlet
tools.r_water_outlet(input="drainage_direction", output="bench_basin", coordinates="640000,220000")
