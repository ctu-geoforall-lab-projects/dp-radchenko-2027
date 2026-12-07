from grass.tools import Tools

tools = Tools()

# Compute a least-cost surface from start point (635000, 216500) across the
# elevation raster, using elevation values as the cost surface.
#
# r.cost requires a single input raster and a single output raster; the -s flag
# writes slope aspect information in addition to the least-cost distance map.
tools.r_cost(
    input="elevation",
    start_points="635000,216500",
    output="bench_cost_surface",
    flags="s",
)
