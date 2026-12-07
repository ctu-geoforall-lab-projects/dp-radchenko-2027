from grass.tools import Tools
import grass.script

tools = Tools()

with grass.script.RegionManager():
    tools.g_region(raster="lakes")

    tools.r_mapcalc(expression="distill_lakes_valid = if(isnull(lakes), null(), 1)")

    tools.r_thin(
        input="distill_lakes_valid",
        output="distill_lakes_thinned_grid",
    )

    tools.r_to_vect(
        input="distill_lakes_thinned_grid",
        output="distill_lakes_skeleton_lines",
        type="line",
    )
