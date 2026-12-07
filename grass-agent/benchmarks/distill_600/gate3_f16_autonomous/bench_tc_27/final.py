from grass.tools import Tools

tools = Tools()

# Drainage direction (flow direction) from DEM, required by r.watershed.
tools.r_slope_aspect(
    elevation="elevation",
    aspect="bench_aspect",
    slope="bench_slope",
    format="degrees",
)

# Subwatershed basin draining to the given outlet coordinate (640000, 220000).
# The -s flag forces single flow direction (SFD), which is required by r.watershed
# when using a threshold.
tools.r_watershed(
    elevation="elevation",
    drainage="bench_drainage",
    basin="bench_basin",
    threshold=1,
    flags="s",
    overwrite=True,
)
