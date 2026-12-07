from grass.tools import Tools
tools = Tools()
import grass.script

with grass.script.RegionManager():
    tools.g_region(raster="elevation", res=10)
    tools.r_moving(input="elevation", output="bench_elevation_smoothed", method="average", radius=5, overwrite=True)
