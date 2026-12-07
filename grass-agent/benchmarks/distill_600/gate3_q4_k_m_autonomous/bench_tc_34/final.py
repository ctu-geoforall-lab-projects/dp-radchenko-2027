from grass.tools import Tools
tools = Tools()

# r.stats.zonal requires a single zone map (CELL integer polygons) and a
# single cover map (FCELL floating-point values). The geology map is CELL,
# so it can be used directly as the zone map. Elevation is FCELL, so it
# can be used directly as the cover map.
tools.r_stats_zonal(
    base="geology",
    cover="elevation",
    method="average",
    output="bench_geology_elevation",
)
