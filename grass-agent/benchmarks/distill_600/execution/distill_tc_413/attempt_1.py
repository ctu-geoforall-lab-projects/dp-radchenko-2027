from grass.tools import Tools
tools = Tools()
import grass.script

with grass.script.RegionManager():
    tools.g_region(raster="elevation")
    tools.r_mapcalc(expression="distill_elev_norm_ratio_float = (elevation - 55.0) / (156.0 - 55.0)")
    tools.r_mapcalc(expression="distill_elev_norm_clamped_float = if(distill_elev_norm_ratio_float < 0.0, 0.0, if(distill_elev_norm_ratio_float > 1.0, 1.0, distill_elev_norm_ratio_float))")
