from grass.tools import Tools
tools = Tools()

import grass.script

# Sample 75 random points across the full extent of the elevation raster.
# The computational region is set (temporarily) to match the elevation raster
# so the points span exactly that extent; the original region is restored after.
with grass.script.RegionManager():
    tools.g_region(raster="elevation")
    tools.v_random(
        output="distill_random_sample_75pts",
        npoints=75,
        seed=42,
    )
