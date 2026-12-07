from grass.tools import Tools

tools = Tools()

# Slope in percent (default), zscale=1.0 meters -> horizontal units,
# overwrite any existing output maps.
tools.r_slope_aspect(
    elevation="elevation",
    slope="bench_slope",
    aspect="bench_aspect",
    format="percent",
    zscale=1.0,
    overwrite=True,
)
