from grass.tools import Tools
tools = Tools()
import grass.script
with grass.script.RegionManager():
    tools.g_region(raster="elevation")
tools.r_slope_aspect(elevation="elevation", pcurvature="bench_profile_curvature")
tools.v_distance(map="schools", to="hospitals", output="schools_hosp_dist", dist="dist", upload="cat")
tools.v_db_addcolumn(map="schools_hosp_dist", columns="double precision")
