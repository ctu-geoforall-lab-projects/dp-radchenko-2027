from grass.tools import Tools
tools = Tools()
v_import_schools_input="schools.shp"
v_import_schools_output="schools"
tools.v_import(input=v_import_schools_input, layer=None, output=v_import_schools_output)
v_buffer_input="schools"
v_buffer_distances=500
v_buffer_output="bench_school_buffers"
tools.v_buffer(input=v_buffer_input, output=v_buffer_output, distances=v_buffer_distances)
