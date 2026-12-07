from grass.tools import Tools

import grass.script

tools = Tools()

# Work on the native grid/resolution of the elevation raster, then restore
# the original computational region afterwards.
with grass.script.RegionManager():
    tools.g_region(raster="elevation")

    # Watershed analysis with a minimum exterior basin size of 3500 cells
    tools.r_watershed(
        elevation="elevation",
        basin="distill_basins_3500_rast",
        threshold=3500,
    )

    # Convert the basin raster zones into vector area polygons
    tools.r_to_vect(
        input="distill_basins_3500_rast",
        output="distill_basins_3500_polys",
        type="area",
    )
