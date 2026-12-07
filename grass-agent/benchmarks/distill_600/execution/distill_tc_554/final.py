from grass.tools import Tools
import grass.script

tools = Tools()

with grass.script.RegionManager():
    tools.g_region(raster="elevation")
    tools.r_slope_aspect(
        elevation="elevation",
        slope="distill_slope_deg_for_flat",
        format="degrees",
        overwrite=True,
    )
    tools.r_mapcalc(
        expression="distill_gentle_high_mask = if(distill_slope_deg_for_flat < 5 && elevation > 100, 1, null())",
        overwrite=True,
    )
