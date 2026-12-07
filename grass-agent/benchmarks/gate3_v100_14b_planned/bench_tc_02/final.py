from grass.tools import Tools
tools = Tools()

# Calculate slope and aspect from the elevation raster
tools.r_slope_aspect(
    elevation="elevation",
    slope="bench_slope",
    aspect="bench_aspect",
    format="degrees",
    precision="FCELL",
    zscale=1.0,
    min_slope=0.0,
    nprocs=0,
    memory=300,
    flags=None,
    overwrite=None,
    verbose=None,
    quiet=None,
    superquiet=None
)
