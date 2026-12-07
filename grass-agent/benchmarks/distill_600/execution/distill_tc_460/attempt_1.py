from grass.tools import Tools
tools = Tools()

tools.r_stats_zonal(
    base="soils",
    cover="elevation",
    method="average",
    output="distill_soils_zonal_mean_elev",
)
