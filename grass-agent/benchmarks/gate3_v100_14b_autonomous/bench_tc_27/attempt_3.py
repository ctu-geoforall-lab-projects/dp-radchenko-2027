from grass.tools import Tools
tools = Tools()

# Set the computational region to match the elevation raster
import grass.script
with grass.script.RegionManager():
    tools.g_region(rast="elevation")

# Compute the drainage direction
tools.r_watershed(elevation="elevation", drainage="drainage_dir")

# Delineate the subwatershed basin
tools.r_drain(input="elevation", direction="drainage_dir", output="drain_path", start_coordinates="640000,220000")

# Extract the basin from the drainage path
tools.r_mapcalc(expression="bench_basin = if(drain_path > 0, 1, null())")
