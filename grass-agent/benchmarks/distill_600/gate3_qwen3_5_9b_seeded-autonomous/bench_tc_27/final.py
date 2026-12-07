from grass.tools import Tools
import grass.script
tools = Tools()
with grass.script.RegionManager():
    tools.g_region(raster="elevation", res=10)
drainage_map = tools.r_watershed(elevation="elevation", drainage="drainage_direction", overwrite=True)
tools.r_water_outlet(input="drainage_direction", output="bench_basin", coordinates="640000,220000", overwrite=True)
