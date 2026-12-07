from grass.tools import Tools
tools = Tools()

# Set the computational region to the elevation raster
import grass.script
with grass.script.RegionManager():
    tools.g_region(raster="elevation")

# Compute flow direction
tools.r_fill_dir(input="elevation", output="elevation_filled", direction="bench_flow_direction")
