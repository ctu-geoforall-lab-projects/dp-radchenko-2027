from grass.tools import Tools
import grass.script

tools = Tools()

with grass.script.RegionManager():
    tools.g_region(raster="lakes")
    tools.r_grow_distance(input="lakes", distance="dist_from_lakes")
    tools.r_mapcalc(
        expression=(
            "distill_lakes_ring_zones = "
            "if(dist_from_lakes <= 50, 1, "
            "if(dist_from_lakes <= 150, 2, "
            "if(dist_from_lakes <= 300, 3, null())))"
        )
    )
