from grass.tools import Tools
tools = Tools()

import grass.script

with grass.script.RegionManager():
    tools.g_region(vector="zipcodes", res=50)
    tools.r_mapcalc(
        expression="distill_zip_elev_norm_50m_float = (elevation - 55.0) / (156.0 - 55.0)"
    )
