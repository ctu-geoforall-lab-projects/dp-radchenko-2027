from grass.tools import Tools
import grass.script

tools = Tools()

with grass.script.RegionManager():
    tools.g_region(raster="elevation")
    tools.v_random(output="distill_random_150_pts", npoints=150)
    tools.v_voronoi(input="distill_random_150_pts", output="distill_random_150_voronoi")
