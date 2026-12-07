from grass.tools import Tools
tools = Tools()

import grass.script

with grass.script.RegionManager():
    tools.g_region(vector="zipcodes", res=50, flags="a")
    tools.r_resamp_interp(
        input="elevation",
        output="distill_zip_elev_bilin_50m_aligned",
        method="bilinear",
        overwrite=True,
    )
    tools.r_mapcalc(
        expression="distill_zip_elev_dev100_50m = double(distill_zip_elev_bilin_50m_aligned - 100.0)",
        overwrite=True,
    )
