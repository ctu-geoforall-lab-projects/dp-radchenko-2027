from grass.tools import Tools

tools = Tools()

# Flow direction (drainage direction) is a CELL raster derived from the
# elevation DEM. r.slope.aspect computes both slope and aspect by default,
# with the -d flag writing only the drainage direction (degrees).
tools.r_slope_aspect(
    elevation="elevation",
    output="bench_flow_direction",
    format="degrees",
    precision="FCELL",
    flags="d",
)
