from grass.tools import Tools
import grass.script

tools = Tools()

with grass.script.RegionManager():
    tools.g_region(raster="elevation")
    tools.r_mapcalc(
        expression="distill_shade_norm_float = float(elevation_shade) / 255.0"
    )
