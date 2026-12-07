from grass.tools import Tools
tools = Tools()

import grass.script
with grass.script.RegionManager():
    tools.g_region(map="geology")

tools.v_rast_stats(
    map="bench_geology_elevation",
    column_prefix=elev,
    layer="1",
    type="area",
    raster="elevation"
)

tools.v_info(input="bench_geology_elevation", verbose=True)
