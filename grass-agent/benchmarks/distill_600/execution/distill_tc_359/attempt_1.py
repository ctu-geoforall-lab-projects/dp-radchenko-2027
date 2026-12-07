from grass.tools import Tools
tools = Tools()

tools.r_slope_aspect(
    elevation="elevation",
    slope="distill_elev_slope_deg_base",
    format="degrees",
)

tools.r_stats_zonal(
    base="basins",
    cover="distill_elev_slope_deg_base",
    method="average",
    output="distill_basins_mean_slope",
)
