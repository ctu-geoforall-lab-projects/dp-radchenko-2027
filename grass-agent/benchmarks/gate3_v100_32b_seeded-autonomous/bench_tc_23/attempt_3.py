from grass.tools import Tools
tools = Tools()
import grass.script

# Set computational region to match the elevation raster
with grass.script.RegionManager():
    tools.g_region(raster="elevation")

# Fill depressions in the elevation raster
tools.r_fill_dir(input="elevation", output="elevation_filled", direction="bench_flow_direction")

# Compute flow direction from the filled elevation raster
tools.r_slope_aspect(elevation="elevation_filled", aspect="aspect_filled")

# Compute flow direction from the elevation raster using aspect
tools.r_flow(elevation="elevation_filled", aspect="aspect_filled", direction="flow_direction")

# Output the flow direction raster
tools.g_rename(raster="flow_direction,bench_flow_direction")
