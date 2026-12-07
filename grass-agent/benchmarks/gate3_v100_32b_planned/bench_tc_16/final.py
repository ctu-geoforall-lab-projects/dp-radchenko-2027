from grass.tools import Tools
tools = Tools()
import grass.script

# Compute a least-cost surface across the elevation raster from start coordinate 635000,216500 using elevation as the cost surface, writing bench_cost_surface
with grass.script.RegionManager():
    tools.g_region(raster="elevation")
    tools.r_cost(input="elevation", output="bench_cost_surface", start_coordinates="635000,216500", memory=300)
