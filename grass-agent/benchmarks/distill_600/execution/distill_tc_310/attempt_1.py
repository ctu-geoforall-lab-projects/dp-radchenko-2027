from grass.tools import Tools
import grass.script

tools = Tools()

# Cross-tabulate basins and geology on the native grid (10 m) of the basins
# raster. A temporary region is used so the user's region is restored after.
with grass.script.RegionManager():
    tools.g_region(raster="basins")
    # r.cross assigns a unique category to every unique combination of the
    # basins and geology category values (geology is resampled to the 10 m
    # basins grid by the region/nearest-neighbor resampling of r.cross).
    tools.r_cross(
        input="basins,geology",
        output="distill_basins_geology_cross",
        flags="z",
        overwrite=True,
    )
