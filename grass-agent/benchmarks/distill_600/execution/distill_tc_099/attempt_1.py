from grass.tools import Tools
import grass.script

tools = Tools()

with grass.script.RegionManager():
    tools.g_region(raster="lakes")
    tools.r_slope_aspect(
        elevation="elevation",
        slope="distill_lakes_aligned_slope",
        format="degrees",
        overwrite=True,
    )
    tools.r_mapcalc(
        expression="distill_lakes_only_slope = if(isnull(lakes), null(), distill_lakes_aligned_slope)",
        overwrite=True,
    )
