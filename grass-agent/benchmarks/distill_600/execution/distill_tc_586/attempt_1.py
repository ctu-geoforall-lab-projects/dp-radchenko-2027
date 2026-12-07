from grass.tools import Tools
tools = Tools()

import grass.script

with grass.script.RegionManager():
    tools.g_region(raster="elevation")
    tools.r_slope_aspect(
        elevation="elevation",
        slope="distill_slope_deg_for_steep",
        format="degrees",
        overwrite=True,
    )
    tools.r_mapcalc(
        expression="distill_steep_over12_mask = if(distill_slope_deg_for_steep > 12, 1, null())"
    )
    tools.r_to_vect(
        input="distill_steep_over12_mask",
        output="distill_steep_over12_polys",
        type="area",
        overwrite=True,
    )
