from grass.tools import Tools
import grass.script

tools = Tools()

with grass.script.RegionManager():
    tools.g_region(raster="lakes")

    tools.r_slope_aspect(
        elevation="elevation",
        aspect="distill_lakes_grid_aspect_deg",
        format="degrees",
    )

    tools.r_mask(raster="lakes", maskcats="*")
    tools.r_mapcalc(
        expression="distill_lakes_masked_aspect = distill_lakes_grid_aspect_deg"
    )
    tools.r_mask(flags="r")
