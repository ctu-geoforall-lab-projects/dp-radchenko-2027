from grass.tools import Tools
tools = Tools()

tools.v_import(input="schools.shp", output="schools_import", overwrite=True)
tools.v_buffer(input="schools_import", output="bench_school_buffers", distance=500, type="point", overwrite=True)
