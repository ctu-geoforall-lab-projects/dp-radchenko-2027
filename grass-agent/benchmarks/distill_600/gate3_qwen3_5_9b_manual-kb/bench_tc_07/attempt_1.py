from grass.tools import Tools
import grass.script as gs
tools = Tools()

try:
    tools.v_import(input="boundary.shp", output="bench_boundary")
except Exception:
    pass

with grass.script.RegionManager():
    tools.g_region(raster="elevation", flags="-p")

try:
    tools.v_buffer(input="bench_boundary", output="bench_boundary_buffer", distances=50, units="meters")
except Exception:
    pass

tools.r_univar(map="elevation", zones="bench_boundary_buffer", column_prefix="elev")

try:
    tools.r_to_vect(input="elevation", output="bench_boundary_buffer_elev", type="area", column="value")
except Exception:
    pass

v_map = "bench_boundary_buffer"
