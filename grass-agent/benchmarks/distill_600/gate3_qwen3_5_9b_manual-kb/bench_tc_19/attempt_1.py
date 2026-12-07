from grass.tools import Tools
tools = Tools()

# Determine current location and region settings to create maps in correct extents
import grass.script as sys_grass

with sys_grass.use_region():
    tools.g_region(flags="-p")

input_raster = "elevation"
output_raster = "bench_elevation_below_200"
threshold = 200.0

# Use r.null to replace all values > threshold with NULL (no data)
# r.null setnull parameter accepts ranges like min-max
tools.r_null(map=input_raster, setnull=threshold)
