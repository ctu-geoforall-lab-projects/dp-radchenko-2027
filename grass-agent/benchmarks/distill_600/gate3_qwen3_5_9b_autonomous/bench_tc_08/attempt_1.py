from grass.tools import Tools
import grass.script

tools = Tools()

with grass.script.RegionManager():
    tools.g_region(raster="elevation")
    
    tools.r_viewshed(input="elevation", output="bench_viewshed", coordinates="635000,216500", observer_elevation=1.75, target_elevation=0.0, max_distance=-1, refraction_coeff=0.14286, memory=500)
