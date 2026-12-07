from grass.tools import Tools
tools = Tools()

import grass.script

with grass.script.RegionManager():
    tools.g_region(raster="elevation")
    tools.r_slope_aspect(
        elevation="elevation",
        slope="distill_elev_slope_deg_s15",
        aspect="distill_elev_aspect_deg_s15",
        format="degrees",
        flags="n",
    )
    tools.r_mapcalc(
        expression=(
            "distill_south_steep_mask = "
            "if(!isnull(distill_elev_slope_deg_s15) && "
            "!isnull(distill_elev_aspect_deg_s15) && "
            "distill_elev_slope_deg_s15 > 8 && "
            "distill_elev_aspect_deg_s15 >= 135 && "
            "distill_elev_aspect_deg_s15 <= 225, 1, 0)"
        )
    )
