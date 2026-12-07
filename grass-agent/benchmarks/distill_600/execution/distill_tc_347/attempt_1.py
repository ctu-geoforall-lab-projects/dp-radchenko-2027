from grass.tools import Tools
tools = Tools()
import grass.script

with grass.script.RegionManager():
    tools.g_region(vector="census", res=20, flags="a")
    tools.r_resamp_interp(input="elevation", output="distill_census_elev_bilinear_20m", method="bilinear")
