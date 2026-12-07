from grass.tools import Tools
tools = Tools()
import grass.script

with grass.script.RegionManager():
    tools.g_region(raster="elevation", res=50, flags="a")
    tools.r_resamp_interp(input="elevation", output="distill_elev_bilinear_50m", method="bilinear", overwrite=True)
