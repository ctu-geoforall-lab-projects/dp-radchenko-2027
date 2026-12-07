import grass.script
from grass.tools import Tools

tools = Tools()

with grass.script.RegionManager():
    tools.g_region(raster="lakes")
    tools.r_random(
        input="lakes",
        npoints="150",
        vector="distill_lakes_sample_150pts",
        seed=42,
    )
