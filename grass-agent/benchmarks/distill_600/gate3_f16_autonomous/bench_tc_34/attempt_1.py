from grass.tools import Tools

tools = Tools()

# Inspect the input raster and vector maps before proceeding.
# geology is a polygon (area) map; elevation is a CELL integer raster.
tools.describe_raster(map_name="elevation")
tools.describe_vector(map_name="geology")

# r.stats.zonal requires both inputs to be available in the current
# computational region, so temporarily match the geology area extent.
import grass.script

with grass.script.RegionManager():
    tools.g_region(raster="geology")
    tools.r_stats_zonal(
        base="geology",
        cover="elevation",
        method="average",
        output="bench_geology_elevation",
    )
