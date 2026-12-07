from grass.tools import Tools
import grass.script

tools = Tools()

with grass.script.RegionManager():
    tools.g_region(vector="boundary_region", res=100)
    tools.r_resamp_interp(
        input="elevation",
        output="distill_region_elev_bilinear_100m",
        method="bilinear",
    )
    tools.r_mapcalc(
        expression="distill_region_elev_norm_100m = distill_region_elev_bilinear_100m / 200.0"
    )
