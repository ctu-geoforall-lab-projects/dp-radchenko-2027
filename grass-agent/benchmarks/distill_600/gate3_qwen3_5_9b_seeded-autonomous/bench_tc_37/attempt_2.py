from grass.tools import Tools
import grass.script
tools = Tools()

with grass.script.RegionManager():
    tools.g_region(raster="elevation", overwrite=True)
    tools.r_slope_aspect(elevation="elevation", pcurvature="bench_profile_curvature", zscale=1.0, overwrite=True, verbose=None, quiet=None, superquiet=None)
