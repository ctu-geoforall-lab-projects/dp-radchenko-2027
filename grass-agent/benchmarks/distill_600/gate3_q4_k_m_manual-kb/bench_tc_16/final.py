from grass.tools import Tools

tools = Tools()

# Least-cost surface (cost map = elevation) from start point 635000,216500.
# r.cost uses a minimum heap and swaps raster pieces in/out of memory as needed,
# so the computational region is not permanently altered by g.region.
tools.r_cost(
    input="elevation",
    output="bench_cost_surface",
    start_coordinates="635000,216500",
)
