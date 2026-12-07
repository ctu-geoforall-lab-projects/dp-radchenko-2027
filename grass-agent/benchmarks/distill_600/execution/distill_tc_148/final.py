from grass.tools import Tools
tools = Tools()

tools.r_slope_aspect(
    elevation="elevation",
    slope="distill_slope_deg_for_norm",
    format="degrees",
    overwrite=True,
)

tools.r_mapcalc(
    expression="distill_slope_elev_pct_ratio = distill_slope_deg_for_norm / elevation * 100.0",
    overwrite=True,
)
