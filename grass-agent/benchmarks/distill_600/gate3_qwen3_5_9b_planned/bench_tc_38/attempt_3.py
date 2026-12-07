from grass.tools import Tools
tools = Tools()
import grass.script
with grass.script.RegionManager():
    tools.g_region(raster="elevation")
tools.r_slope_aspect(elevation="elevation", pcurvature="bench_profile_curvature")
tools.v_distance(from="schools", to="hospitals", upload=["dist"], column="dist")
