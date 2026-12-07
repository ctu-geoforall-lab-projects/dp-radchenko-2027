from grass.tools import Tools
tools = Tools()

# Set the computational region to match the elevation raster
import grass.script
with grass.script.RegionManager():
    tools.g_region(rast="elevation")

# Compute the drainage direction
tools.r_watershed(elevation="elevation", drainage="drainage_dir")

# Delineate the subwatershed basin
tools.r_basin(elevation="elevation", drainage="drainage_dir", coordinates="640000,220000", basin="bench_basin")
