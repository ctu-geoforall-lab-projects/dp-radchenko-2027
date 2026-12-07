from grass.tools import Tools
tools = Tools()

tools.r_slope_aspect(
    elevation="elevation",
    slope="distill_slope_deg_for_power",
    format="degrees",
    overwrite=True,
)
tools.r_mapcalc(
    expression="distill_stream_power_proxy_float = sqrt(elevation) * tan(distill_slope_deg_for_power)",
    overwrite=True,
)
