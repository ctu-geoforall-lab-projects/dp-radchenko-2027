from grass.tools import Tools
tools = Tools()

import grass.script

with grass.script.RegionManager():
    # Work on the native grid/resolution of the elevation raster
    tools.g_region(raster="elevation")

    # Terrain slope in degrees from the elevation raster (native grid)
    tools.r_slope_aspect(
        elevation="elevation",
        slope="distill_slope_deg_for_cost",
        format="degrees",
        precision="FCELL",
        overwrite=True,
    )

    # Cumulative cost surface from hospitals across the slope cost surface
    tools.r_cost(
        input="distill_slope_deg_for_cost",
        start_points="hospitals",
        output="distill_hospitals_slope_cost",
        overwrite=True,
    )
