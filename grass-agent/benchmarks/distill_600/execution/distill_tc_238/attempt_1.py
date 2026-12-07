from grass.tools import Tools
tools = Tools()

tools.r_stats_zonal(
    base="basins",
    cover="elevation_shade",
    method="average",
    output="distill_basins_mean_shade",
)
