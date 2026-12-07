from grass.tools import Tools
tools = Tools()
import grass.script

# Import schools.shp
tools.v_import(input="schools.shp", output="schools", flags="o")

# Create 500-meter buffers around the schools
with grass.script.RegionManager():
    tools.r_buffer(input="schools", output="bench_school_buffers", distances=500, units="meters")
