from grass.tools import Tools
tools = Tools()

input_elevation = "elevation"
start_coords = "635000,216500"
output_map = "bench_cost_surface"

tools.r_cost(input=input_elevation, output=output_map, start_coordinates=start_coords)
