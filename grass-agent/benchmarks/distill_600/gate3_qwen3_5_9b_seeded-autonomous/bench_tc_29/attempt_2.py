from grass.tools import Tools
tools = Tools()
import grass.script
with grass.script.RegionManager():
    tools.v_import(input="schools.shp", output="schools@PERMANENT")
tools.g_region(vector="schools@PERMANENT")
tools.r_buffer(input="schools@PERMANENT", output="bench_school_buffers", distances=500, units="meters")
