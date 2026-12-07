from grass.tools import Tools
import grass.script

tools = Tools()

with grass.script.RegionManager():
    tools.g_region(raster="elevation")
    tools.r_mapcalc(
        expression=(
            "distill_elev_band_90_to_130 = "
            "if(!isnull(elevation) && elevation >= 90 && elevation <= 130, 1, 0)"
        )
    )
