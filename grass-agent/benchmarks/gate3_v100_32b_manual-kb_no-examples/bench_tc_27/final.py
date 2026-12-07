from grass.tools import Tools
tools = Tools()
import grass.script

# Compute drainage direction using r.watershed
drainage_map = "drainage_direction"
tools.r_watershed(elevation="elevation", drainage=drainage_map)

# Delineate the subwatershed basin using r.water.outlet
with grass.script.RegionManager():
    tools.g_region(raster="elevation")
    tools.r_water_outlet(input=drainage_map, output="bench_basin", coordinates="640000,220000")
