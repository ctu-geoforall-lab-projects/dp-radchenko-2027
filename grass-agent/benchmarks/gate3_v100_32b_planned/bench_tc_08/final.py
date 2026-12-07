from grass.tools import Tools
tools = Tools()
import grass.script

with grass.script.RegionManager():
    tools.g_region(raster="elevation")
    tools.r_viewshed(input="elevation", output="bench_viewshed", coordinates="635000,216500", observer_elevation=1.75, target_elevation=0.0, max_distance=-1, direction_range=None, refraction_coeff=0.14286, memory=500, directory=None, flags="b", overwrite=True)
