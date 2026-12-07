from grass.tools import Tools

tools = Tools()

# r.stats.zonal averages elevation (CELL map) by geology (area map)
tools.r_stats_zonal(
    base="geology",
    cover="elevation",
    method="average",
    output="bench_geology_elevation",
)
