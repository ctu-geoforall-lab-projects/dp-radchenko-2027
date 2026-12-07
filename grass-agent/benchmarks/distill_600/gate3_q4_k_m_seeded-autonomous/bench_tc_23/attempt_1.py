from grass.tools import Tools

tools = Tools()

# Compute flow direction (downhill) from the elevation raster.
# r.flow uses a vector-grid algorithm with 8 directions and traces
# flow lines downhill along steepest descent. The -d flag ensures that
# the output is a true drainage direction map, not upslope flowlines.
tools.r_flow(
    elevation="elevation",
    direction="bench_flow_direction",
    flags="d",
    overwrite=True,
)
