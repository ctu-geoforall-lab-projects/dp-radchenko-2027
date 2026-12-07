from grass.tools import Tools
tools = Tools()
import grass.script

# Step 1: Resample the elevation map to a higher resolution using a 5x5 moving average window
# We need to adjust the computational region to match the resolution of the elevation map
with grass.script.RegionManager():
    tools.g_region(raster="elevation", res=2)  # Using a finer resolution to ensure a 5x5 window fits well
    tools.r_resamp_rst(input="elevation", ew_res=10, ns_res=10, elevation="elevation_resampled", tension=40)

# Step 2: Smooth the resampled elevation map using r.neighbors for 5x5 moving average
tools.r_neighbors(input="elevation_resampled", output="bench_elevation_smoothed", size=5, method="average")
