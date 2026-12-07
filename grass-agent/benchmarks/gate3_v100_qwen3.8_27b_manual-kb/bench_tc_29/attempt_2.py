from grass.tools import Tools
tools = Tools()

tools.v_in_ogr(input="schools.shp", output="schools")
tools.v_buffer(input="schools", output="bench_school_buffers", distance=500, units="meters")
