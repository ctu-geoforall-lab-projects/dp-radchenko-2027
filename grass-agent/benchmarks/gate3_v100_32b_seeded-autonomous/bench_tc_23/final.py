from grass.tools import Tools
tools = Tools()
import grass.script

# Set computational region to match the elevation raster
with grass.script.RegionManager():
    tools.g_region(raster="elevation")

# Fill depressions in the elevation raster
tools.r_fill_dir(input="elevation", output="elevation_filled", direction="bench_flow_direction")

# Compute flow direction from the filled elevation raster
tools.r_flow(elevation="elevation_filled", direction="bench_flow_direction")
