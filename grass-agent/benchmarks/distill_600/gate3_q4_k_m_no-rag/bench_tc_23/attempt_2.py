from grass.tools import Tools

tools = Tools()

# Flow direction (drainage direction) is computed from the elevation raster.
# The "d" prefix in the output name indicates a directional raster (degrees).
tools.r_slope_aspect(
    elevation="elevation",
    slope="bench_slope",
    aspect="bench_aspect",
    format="degrees",
)
tools.r_dflow_direction(
    input="bench_slope",
    output="bench_flow_direction",
    format="degrees",
)
