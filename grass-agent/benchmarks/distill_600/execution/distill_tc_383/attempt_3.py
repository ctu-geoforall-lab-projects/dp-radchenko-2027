from grass.tools import Tools
tools = Tools()

import grass.script

with grass.script.RegionManager():
    tools.g_region(raster="elevation")
    tools.v_surf_idw(
        input="elev_points",
        layer="1",
        column
