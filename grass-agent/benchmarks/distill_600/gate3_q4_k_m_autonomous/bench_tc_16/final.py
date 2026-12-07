from grass.tools import Tools
tools = Tools()

# Least-cost surface from start point (635000,216500) using elevation as the cost surface.
# r.cost requires a single-cell starting point; the given coordinate is already a single cell (integer coords).
tools.r_cost(
    input="elevation",
    output="bench_cost_surface",
    start_coordinates="635000,216500",
)
