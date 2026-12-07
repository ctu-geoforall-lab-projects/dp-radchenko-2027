from grass.tools import Tools
tools = Tools()

import grass.script

with grass.script.RegionManager():
    tools.g_region(vector="census", res="40", flags="a")
    tools.r_resamp_interp(
        input="elevation",
        output="distill_census_elev_bilin_40m",
        method="bilinear",
    )
    tools.r_mapcalc(
        expression="distill_census_elev_norm_40m_float = (distill_census_elev_bilin_40m - 50.0) / 110.0"
    )
