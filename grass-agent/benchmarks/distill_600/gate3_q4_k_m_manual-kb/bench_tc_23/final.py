from grass.tools import Tools

tools = Tools()

# Compute flow direction (downhill) from the elevation raster.
# r.slope.aspect uses a D8 algorithm by default, producing discrete flow
# directions in degrees counter-clockwise from north. The output is a
# raster map of flow direction angles.
tools.r_slope_aspect(
    elevation="elevation",
    aspect="bench_flow_direction",
)
