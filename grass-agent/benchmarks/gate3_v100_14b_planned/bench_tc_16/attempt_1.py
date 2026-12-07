from grass.tools import Tools
tools = Tools()

# Compute the least-cost surface from the start coordinate
tools.r_cost(
    input="elevation",
    output="bench_cost_surface",
    start_coordinates="635000,216500",
    flags="-k"
)
