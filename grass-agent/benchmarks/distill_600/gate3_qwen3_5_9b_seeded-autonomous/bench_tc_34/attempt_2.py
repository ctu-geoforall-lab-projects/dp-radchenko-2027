from grass.tools import Tools
import grass.script
tools = Tools()

# Temporarily switch region to elevation (required for v.rast.stats)
with grass.script.RegionManager():
    tools.g_region(raster="elevation")

# Compute mean elevation per geology polygon
result_map = "bench_geology_elevation"

tools.v_rast_stats(
    map=result_map,
    layer="1",
    type="area",
    raster="elevation",
    column_prefix="",
    method="average"
)
