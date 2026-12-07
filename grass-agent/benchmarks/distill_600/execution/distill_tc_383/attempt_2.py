from grass.tools import Tools
tools = Tools()

import grass.script

with grass.script.RegionManager():
    tools.g_region(raster="elevation")
    tools.v_surf_idw(
        input="elev_points",
        column="value",
        npoints=12,
        power=2.0,
        output="distill_elev_pts_idw",
        overwrite=True,
    )
