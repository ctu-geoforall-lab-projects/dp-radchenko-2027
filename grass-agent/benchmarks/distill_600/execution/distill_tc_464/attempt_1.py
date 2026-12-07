from grass.tools import Tools
import grass.script

tools = Tools()

with grass.script.RegionManager():
    tools.g_region(raster="elevation", res=30)
    tools.r_resamp_interp(input="elevation", output="distill_elev_bilinear_30m", method="bilinear")
    tools.r_slope_aspect(elevation="distill_elev_bilinear_30m", slope="distill_slope_from_bilin_30m", format="degrees")
