from grass.tools import Tools
tools = Tools()

import grass.script

# Copy the geology polygons to the output map so per-polygon statistics
# can be written into its attribute table.
tools.g_copy(vector="geology,bench_geology_elevation", overwrite=True)

# v.rast.stats needs a raster region aligned to the raster grid
# (elevation: 10 m resolution). Use a temporary region so the
# user's original computational region is restored afterwards.
with grass.script.RegionManager():
    tools.g_region(raster="elevation")
    tools.v_rast_stats(
        map="bench_geology_elevation",
        raster="elevation",
        column_prefix="elev",
        method="average",
        type="area",
        overwrite=True,
    )
