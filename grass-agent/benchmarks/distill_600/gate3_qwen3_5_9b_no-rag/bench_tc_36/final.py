from grass.tools import Tools
import grass.script

tools = Tools()

with grass.script.RegionManager():
    tools.g_region(raster="elevation")

    aspect_raster = "aspect"
    tools.r_slope_aspect(elevation="elevation", aspect=aspect_raster)

    north_facing_raster = "north_facing"
    tools.r_mapcalc(expression=f"{north_facing_raster} = (aspect >= 315) + ((aspect < 45) * 1)")
