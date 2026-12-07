from grass.tools import Tools
tools = Tools()
input_map = "hospitals"
output_map = "bench_hospitals_hull"
tools.v_hull(input=input_map, output=output_map)
