from grass.tools import Tools
import grass.script
tools = Tools()
with grass.script.RegionManager():
    tools.v_import(input="schools.shp", output="schools@PERMANENT")
    tools.r_buffer(input="schools@PERMANENT", output="bench_school_buffers", distances=500, units="meters", overwrite=True)
