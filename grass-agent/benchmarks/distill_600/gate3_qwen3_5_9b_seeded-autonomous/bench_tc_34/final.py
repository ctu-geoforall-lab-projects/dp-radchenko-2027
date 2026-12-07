from grass.tools import Tools

tools = Tools()

# Temporarily switch region to elevation (required for v.rast.stats)
with gs.RegionManager():
    tools.g_region(raster="elevation")

# Compute mean elevation per geology polygon
# v.rast.stats needs column_prefix + method; we request average only
result_map = "bench_geology_elevation"

tools.v_rast_stats(
    map=result_map,
    layer="1",
    type="area",
    raster="elevation",
    column_prefix="",
    method="average"
)
