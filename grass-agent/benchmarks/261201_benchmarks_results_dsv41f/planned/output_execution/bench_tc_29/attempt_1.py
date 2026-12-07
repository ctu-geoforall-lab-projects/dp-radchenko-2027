from grass.tools import Tools
tools = Tools()

tools.v_import(input="schools.shp", output="schools_imported")
tools.v_buffer(input="schools_imported", output="bench_school_buffers", distance=500, overwrite=True)
