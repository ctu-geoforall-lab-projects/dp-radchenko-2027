from grass.tools import Tools
tools = Tools()

# Get the current region settings
current_region = tools.g_region(flags="g")

# Calculate the new resolution based on the current region extent and a 5x5 window
ew_res = (current_region["ew_extent"] / current_region["cols"]) * 5
ns_res = (current_region["ns_extent"] / current_region["rows"]) * 5

# Set the computational region to the new resolution
import grass.script
with grass.script.RegionManager():
    tools.g_region(ew_res=ew_res, ns_res=ns_res)

# Smooth the elevation raster with a 5x5 moving average window
tools.r_resamp_rst(input="elevation", ew_res=ew_res, ns_res=ns_res, elevation="bench_elevation_smoothed")
