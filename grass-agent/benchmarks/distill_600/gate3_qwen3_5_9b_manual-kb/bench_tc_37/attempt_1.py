from grass.tools import Tools
tools = Tools()
import grass.script
with grass.script.RegionManager():
    tools.r_slope_aspect(elevation="elevation", pcurvature="bench_profile_curvature")
