from grass.tools import Tools
tools = Tools()

import grass.script
with grass.script.RegionManager():
    tools.v_surf_rst(
        input="elev_points",
        elevation="bench_interpolated_elevation",
        tension=40.,
        dmin=None,
        smooth=None,
        overwrite=True
    )
