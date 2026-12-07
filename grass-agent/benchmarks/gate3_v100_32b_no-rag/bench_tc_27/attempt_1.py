from grass.tools import Tools
tools = Tools()
import grass.script

with grass.script.RegionManager():
    tools.g_region(raster="elevation", res=5)
    tools.r_slope_aspect(elevation="elevation", aspect="aspect", format="degrees")
    tools.r_water_outlet(input="elevation", output="drainage_direction", coordinates="640000,220000", direction="drainage_direction")
    tools.r_watershed(elevation="elevation", drainage="drainage_direction", basin="bench_basin", coordinates="640000,220000")
