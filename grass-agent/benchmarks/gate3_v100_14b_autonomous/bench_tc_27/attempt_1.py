from grass.tools import Tools
tools = Tools()

# Inspect the elevation raster to verify its properties
elevation_info = tools.describe_raster(map_name="elevation")
print(elevation_info)

# Set the computational region to match the elevation raster
import grass.script
with grass.script.RegionManager():
    tools.g_region(rast="elevation")

# Compute the drainage direction
tools.r_watershed(elevation="elevation", drainage="drainage_dir")

# Delineate the subwatershed basin
tools.r_basin(elevation="elevation", drainage="drainage_dir", coordinates="640000,220000", basin="bench_basin")
