from grass.tools import Tools

tools = Tools()

# Compute least-cost surface from start coordinate (635000, 216500)
# using elevation as the cost surface.
tools.r_cost(
    input="elevation",
    output="bench_cost_surface",
    start_coordinates="635000,216500",
    overwrite=True,
)
