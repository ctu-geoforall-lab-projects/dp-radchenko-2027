from grass.tools import Tools
import os
tools = Tools()

tools.v_import(input="schools.shp", output="schools")

distances_list = [500]
units_str = "meters"
input_map_name = "schools"
output_map_name = "bench_school_buffers"

try:
    tools.r_buffer(input=input_map_name, output=output_map_name, distances=distances_list, units=units_str)
except Exception as e:
    if hasattr(e, 'message') and 'buffer' in e.message.lower():
        raise
