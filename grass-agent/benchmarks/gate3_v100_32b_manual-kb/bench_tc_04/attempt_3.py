from grass.tools import Tools
tools = Tools()
import grass.script

with grass.script.RegionManager():
    tools.r_region(raster="basins", flags="a")
    tools.g_region(resolution="30")
    tools.v_to_rast(input="boundary_region", output="bench_region_raster", type="area", use="cat")
