from grass.tools import Tools
import grass.script

tools = Tools()

with grass.script.RegionManager():
    tools.g_region(raster="elevation")
    tools.v_surf_idw(
        input="elev_points",
        column="value",
        output="distill_elev_idw_from_pts",
        npoints=12,
        power=2.0,
    )
