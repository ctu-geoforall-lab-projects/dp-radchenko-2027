from grass.tools import Tools
import grass.script

tools = Tools()

with grass.script.RegionManager():
    tools.g_region(raster="lakes")
    tools.r_clump(
        input="lakes",
        output="distill_lakes_clumped_ids",
        flags="d",
        overwrite=True,
    )
    tools.r_to_vect(
        input="distill_lakes_clumped_ids",
        output="distill_lakes_clump_polys",
        type="area",
        column="value",
        overwrite=True,
    )
