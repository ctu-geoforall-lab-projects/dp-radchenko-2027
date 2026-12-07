from grass.tools import Tools
tools = Tools()

import grass.script

with grass.script.RegionManager():
    tools.g_region(vector="zipcodes", res="25", flags="a")
    tools.r_resamp_interp(
        input="elevation",
        output="distill_zip_elev_bicubic_25m",
        method="bicubic",
    )
