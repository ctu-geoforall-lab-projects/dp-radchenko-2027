from grass.tools import Tools
import grass.script

tools = Tools()

with grass.script.RegionManager():
    tools.g_region(raster="elevation")
    tools.r_slope_aspect(
        elevation="elevation",
        slope="distill_slope_for_tan",
        format="degrees",
        precision="FCELL",
    )
    tools.r_mapcalc(
        expression="distill_slope_tan_float = tan(distill_slope_for_tan * 0.0174532925199433)"
    )
