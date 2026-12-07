from grass.tools import Tools
tools = Tools()

# Set the computational region to match the elevation raster
import grass.script
with grass.script.RegionManager():
    tools.g_region(raster="elevation")

# Compute the least-cost surface from the start coordinate (635000, 216500)
tools.r_cost(input="elevation", output="bench_cost_surface", start_coordinates="635000,216500", overwrite=True)
