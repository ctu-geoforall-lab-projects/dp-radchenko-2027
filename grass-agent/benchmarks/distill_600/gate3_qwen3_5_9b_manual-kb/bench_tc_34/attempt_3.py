from grass.tools import Tools
import grass.script
tools = Tools()

with grass.script.RegionManager():
    tools.g_region(vector="geology")

try:
    tools.v_rast_stats(map="bench_geology_elevation", column_prefix="elev", layer="1", type="area", raster="elevation", overwrite=True)
except Exception:
    pass

tools.v_info(map="bench_geology_elevation", verbose=True)
