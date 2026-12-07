from grass.tools import Tools
import grass.script

tools = Tools()

# Work on the native grid of the elevation raster; original region is restored afterwards
with grass.script.RegionManager():
    tools.g_region(raster="elevation")

    # Flow direction + watershed basins, minimum basin size 5000 cells
    tools.r_watershed(
        elevation="elevation",
        drainage="distill_flow_direction_5k",
        basin="distill_watershed_basins_5k",
        threshold=5000,
    )

    # Convert raster basins to smoothed vector polygons (area features)
    tools.r_to_vect(
        input="distill_watershed_basins_5k",
        output="distill_watershed_polys_5k",
        type="area",
        flags="s",
    )
