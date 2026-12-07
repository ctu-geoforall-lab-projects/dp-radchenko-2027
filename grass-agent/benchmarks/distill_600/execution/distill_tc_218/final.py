from grass.tools import Tools
import grass.script

tools = Tools()

with grass.script.RegionManager():
    tools.g_region(raster="lakes")
    tools.r_grow_distance(input="lakes", distance="lakes_dist_tmp")
    tools.r_mapcalc(
        expression="distill_lakes_distance_rings = if(isnull(lakes), if(lakes_dist_tmp <= 50, 1, if(lakes_dist_tmp <= 150, 2, if(lakes_dist_tmp <= 300, 3, null()))), null())"
    )
