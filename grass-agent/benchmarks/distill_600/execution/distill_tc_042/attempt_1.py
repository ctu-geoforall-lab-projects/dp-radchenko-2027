from grass.tools import Tools
tools = Tools()

tools.r_stats_zonal(
    base="basins",
    cover="elevation",
    method="average",
    output="distill_basins_mean_elev",
)
