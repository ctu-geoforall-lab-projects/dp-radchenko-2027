from grass.tools import Tools
import grass.script

tools = Tools()

with grass.script.RegionManager():
    tools.g_region(raster="lakes")
    tools.r_grow(
        input="lakes",
        output="distill_lakes_grown_tmp",
        radius=5,
        metric="euclidean",
        new=1,
    )
    tools.r_mapcalc(
        expression="distill_lakes_expanded_5cells = if(isnull(lakes), distill_lakes_grown_tmp, lakes)"
    )
