from grass.tools import Tools
import grass.script

tools = Tools()

with grass.script.RegionManager():
    tools.g_region(raster="elevation", res=25)
    tools.r_resamp_interp(
        input="elevation",
        output="distill_elev_bilinear_25m",
        method="bilinear",
    )
    tools.r_mapcalc(
        expression="distill_elev_resample_diff_float = distill_elev_bilinear_25m - elevation"
    )
