from grass.tools import Tools
tools = Tools()

# Inspect the input raster and vector maps before proceeding.
tools.describe_raster(map_name="elevation")
tools.describe_vector(map_name="geology")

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
