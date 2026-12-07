from grass.tools import Tools
tools = Tools()

# Use r.walk to compute the least-cost surface
tools.r_walk(
    elevation="elevation",
    friction="elevation",  # Using elevation as friction cost for simplicity
    output="bench_cost_surface",
    start_coordinates="635000,216500"
)
