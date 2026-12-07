from grass.tools import Tools
tools = Tools()

import grass.script

with grass.script.RegionManager():
    tools.g_region(raster="elevation")

    tools.r_slope_aspect(
        elevation="elevation",
        slope="distill_slope_for_flat_zones",
        format="degrees",
        overwrite=True,
    )

    tools.r_mapcalc(
        expression="distill_flat_zones_mask = if(distill_slope_for_flat_zones < 3, 1, null())",
        overwrite=True,
    )

    tools.r_to_vect(
        input="distill_flat_zones_mask",
        output="distill_flat_zones_polys",
        type="area",
        overwrite=True,
    )
