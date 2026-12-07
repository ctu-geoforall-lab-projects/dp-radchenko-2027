from grass.tools import Tools
tools = Tools()
tools.v_import(input="schools.shp", output="schools", overwrite=True)
tools.r_buffer(input="schools", output="bench_school_buffers", distances=500, units="meters", overwrite=True)
