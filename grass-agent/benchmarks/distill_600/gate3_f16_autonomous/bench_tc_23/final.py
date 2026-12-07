from grass.tools import Tools

tools = Tools()

# Flow direction (drainage direction) is a CELL raster derived from the
# elevation DEM (FCELL/DCELL floating-point). r.slope.aspect only works on
# integer CELL rasters, so we use r.flowdirection Dijkstra instead.
tools.r_flowdirection(
    input="elevation",
    output="bench_flow_direction",
    format="d8",
)
