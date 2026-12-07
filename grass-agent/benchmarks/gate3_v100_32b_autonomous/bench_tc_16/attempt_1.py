from grass.tools import Tools
tools = Tools

# Inspect the elevation raster to understand its data type and range
describe_raster(map_name="elevation")

# Manual card for r.cost to understand parameters and flags
get_manual_card(module_name="r.cost")

# Assuming elevation is a suitable cost surface and we proceed with the task

# Set the computational region to match the elevation raster
import grass.script
with grass.script.RegionManager():
    tools.g_region(raster="elevation")

# Compute the least-cost surface from the start coordinate (635000, 216500)
tools.r_cost(input="elevation", output="bench_cost_surface", coordinate="635000,216500", overwrite=True)
