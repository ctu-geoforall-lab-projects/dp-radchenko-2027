from grass.tools import Tools
tools = Tools()

with grass.script.RegionManager():
    tools.v_import(input="schools.shp", output="schools")
    tools.v_buffer(input="schools", output="school_buffers", distances=500, units="meters")
