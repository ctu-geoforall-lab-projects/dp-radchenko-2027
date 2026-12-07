from grass.tools import Tools
tools = Tools()
import grass.script
with grass.script.RegionManager():
    tools.g_region(raster="elevation")
output_map = "bench_named_geology"
input_map = "geology"
tools.v_extract(input=input_map, output=output_map, type="area", where="'GEO_NAME' IS NOT NULL")
