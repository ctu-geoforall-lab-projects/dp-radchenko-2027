from grass.tools import Tools
tools = Tools()

# Least-cost surface across the elevation raster, using elevation as the cost surface
tools.r_cost(
    input="elevation",
    output="bench_cost_surface",
    start_coordinates="635000,216500",
)
