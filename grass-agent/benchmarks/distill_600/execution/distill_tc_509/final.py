from grass.tools import Tools
tools = Tools()

import grass.script

with grass.script.RegionManager():
    tools.g_region(raster="elevation")
    tools.r_contour(
        input="elevation",
        output="distill_elev_contours_10m_step",
        step=10,
        minlevel=60,
        maxlevel=150,
    )
