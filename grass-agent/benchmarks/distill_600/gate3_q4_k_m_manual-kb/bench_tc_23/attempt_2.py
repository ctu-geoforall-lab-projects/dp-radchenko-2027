from grass.tools import Tools

tools = Tools()

# Compute flow direction (downhill) from the elevation raster.
# r.flow uses a D8 algorithm by default, producing continuous flow lines
# across all 8 directions between grid cells. The output is a raster map of
# flow direction angles in degrees counter-clockwise from north.
tools.r_flow(
    elevation="elevation",
    flowdirection="bench_flow_direction",
)
