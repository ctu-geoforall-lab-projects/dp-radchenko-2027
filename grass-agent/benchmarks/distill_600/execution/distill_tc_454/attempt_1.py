from grass.tools import Tools
tools = Tools()

import grass.script

with grass.script.RegionManager():
    tools.g_region(raster="geology")
    tools.r_clump(
        input="geology",
        output="distill_geology_diag_patches",
        flags="d",
        title="Diagonal contiguous patches of identical geology categories",
        overwrite=True,
    )
