from grass.tools import Tools
tools = Tools()
import grass.script
with grass.script.RegionManager():
    tools.g_region(vector="boundary_region")
tools.v_to_rast(input="boundary_region", type="area", use="cat", output="bench_region_raster", overwrite=True)
