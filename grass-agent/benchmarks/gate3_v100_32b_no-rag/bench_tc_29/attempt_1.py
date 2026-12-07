from grass.tools import Tools
tools = Tools()
import grass.script

# Import schools.shp
tools.v_import(input="schools.shp", output="schools")

# Create 500-meter buffers around the schools
with grass.script.RegionManager():
    tools.g_region(vector="schools", res=1)
    tools.v_buffer(input="schools", output="bench_school_buffers", distance=500)
