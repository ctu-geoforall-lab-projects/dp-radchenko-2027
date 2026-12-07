from grass.tools import Tools

tools = Tools()

# Least-cost surface (r.cost) from start point 635000,216500 across the
# elevation raster, using elevation values as the cost surface.
tools.r_cost(
    input="elevation",
    output="bench_cost_surface",
    start_points="635000,216500",
    overwrite=True,
)
