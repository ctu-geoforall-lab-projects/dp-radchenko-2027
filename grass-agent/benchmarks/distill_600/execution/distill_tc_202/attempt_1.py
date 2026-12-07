from grass.tools import Tools
tools = Tools()
import grass.script

with grass.script.RegionManager():
    tools.g_region(vector="boundary_state", res=500)
    tools.r_resamp_interp(input="elevation", output="distill_state_elev_bicubic_500m", method="bicubic")
    tools.r_mapcalc(expression="distill_state_elev_zscore_500m_float = (double(distill_state_elev_bicubic_500m) - 100.0) / 50.0")
