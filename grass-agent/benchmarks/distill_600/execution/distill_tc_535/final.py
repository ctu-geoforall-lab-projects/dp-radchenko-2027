from grass.tools import Tools
tools = Tools()

import grass.script

# The elev_points attribute table contains columns 'cat' and 'value'
# (there is no 'zcat' column), so the continuous value column is 'value'.
with grass.script.RegionManager():
    tools.g_region(raster="elevation", res=50)
    tools.v_surf_idw(
        input="elev_points",
        column="value",
        output="distill_elev_idw_50m",
        npoints=12,
        power=2.0,
    )
