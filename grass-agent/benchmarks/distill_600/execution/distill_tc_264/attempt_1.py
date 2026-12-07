from grass.tools import Tools
import grass.script

tools = Tools()

with grass.script.RegionManager():
    tools.g_region(raster="elevation")
    tools.r_random(
        input="elevation",
        npoints=150,
        vector="distill_elev_sample_150pts",
        seed=42,
        overwrite=True,
    )
