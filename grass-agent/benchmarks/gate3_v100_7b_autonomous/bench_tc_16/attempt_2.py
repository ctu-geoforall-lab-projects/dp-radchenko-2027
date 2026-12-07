from grass.tools import Tools
tools = Tools()

# Define the start point and cost surface
start_point = "635000,216500"
cost_surface = "elevation"

# Compute the least-cost surface
tools.r_cost(distance="bench_cost_surface", start_coordinates=start_point, input=cost_surface)
