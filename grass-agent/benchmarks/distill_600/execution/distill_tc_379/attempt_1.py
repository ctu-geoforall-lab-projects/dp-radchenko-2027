from grass.tools import Tools

tools = Tools()

import grass.script

with grass.script.RegionManager():
    tools.g_region(raster="elevation")
    tools.v_to_rast(
        input="geology",
        output="distill_geology_vec_to_rast",
        use="cat",
        type="area",
        overwrite=True,
    )
