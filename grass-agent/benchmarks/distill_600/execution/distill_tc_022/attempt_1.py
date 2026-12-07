from grass.tools import Tools
import grass.script

tools = Tools()

with grass.script.RegionManager():
    tools.g_region(raster="elevation")
    tools.r_mapcalc(
        expression="distill_elev_norm_float = (elevation - 50.0) / 120.0"
    )
