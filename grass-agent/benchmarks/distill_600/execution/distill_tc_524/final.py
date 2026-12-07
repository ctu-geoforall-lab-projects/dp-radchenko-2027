from grass.tools import Tools
tools = Tools()

import grass.script

with grass.script.RegionManager():
    tools.g_region(vector="census", res="20", flags="a")
    tools.r_mapcalc(expression="distill_census_elev_norm_20m = (elevation - 50.0) / 110.0")
