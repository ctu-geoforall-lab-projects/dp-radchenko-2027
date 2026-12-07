from grass.tools import Tools
tools = Tools()

import grass.script

# Delineate basins on the native elevation grid (threshold = 3000 cells)
with grass.script.RegionManager():
    tools.g_region(raster="elevation")
    tools.r_watershed(
        elevation="elevation",
        basin="distill_basins_3k_grid",
        threshold=3000,
        flags="s",
    )

# Convert the raster basins into vector area polygons
tools.r_to_vect(
    input="distill_basins_3k_grid",
    output="distill_basins_3k_polygons",
    type="area",
    flags="s",
)
