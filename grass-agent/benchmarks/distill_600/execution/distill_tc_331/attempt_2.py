from grass.tools import Tools
import grass.script

tools = Tools()

with grass.script.RegionManager():
    tools.g_region(
        n="228500",
        s="215000",
        e="645000",
        w="630000",
        nsres="10",
        ewres="10",
    )
    tools.v_surf_idw(
        input="elev_points",
        column="value",
        output="distill_elev_pts_idw12",
        npoints=12,
        power=2.0,
        quiet=True,
    )
