from grass.tools import Tools
import grass.script

tools = Tools()

with grass.script.RegionManager():
    tools.g_region(raster="elevation", res=40)
    tools.v_surf_idw(
        input="elev_points",
        column="value",
        output="distill_elev_pts_idw_40m",
        npoints=12,
        power=2.0,
    )
