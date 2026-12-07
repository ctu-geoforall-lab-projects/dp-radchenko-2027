from grass.tools import Tools
import grass.script
tools = Tools()

# Temporarily switch region to elevation (required for v.rast.stats)
with grass.script.RegionManager():
    tools.g_region(raster="elevation")

# Compute mean elevation per geology polygon
result_map = "bench_geology_elevation"

# Use 'elev' as column_prefix to avoid DBF naming issues with empty string.
# This creates a column named 'elev_average' in the vector attribute table.
tools.v_rast_stats(
    map=result_map,
    layer="1",
    type="area",
    raster="elevation",
    column_prefix="elev",
    method="average"
)
