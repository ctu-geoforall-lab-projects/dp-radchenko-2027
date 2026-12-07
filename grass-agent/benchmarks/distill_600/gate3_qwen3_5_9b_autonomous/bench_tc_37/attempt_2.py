from grass.tools import Tools
import grass.script as script
tools = Tools()

with grass.script.RegionManager():
    tools.g_region(raster="elevation@PERMANENT")
    
    tools.r_slope_aspect(
        elevation="elevation",
        pcurvature=True,
        overwrite=True,
        output="bench_profile_curvature"
    )
