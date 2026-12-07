from grass.tools import Tools
import grass.script

tools = Tools()

with grass.script.RegionManager():
    tools.g_region(vector="zipcodes", res=50, flags="a")
    tools.r_resamp_interp(
        input="elevation",
        output="distill_zip_elev_bilinear_50m",
        method="bilinear",
    )
