from grass.tools import Tools
tools = Tools()

import grass.script

with grass.script.RegionManager():
    tools.g_region(raster="geology")
    tools.v_to_rast(
        input="hospitals",
        type="point",
        use="cat",
        output="distill_hospitals_geol_grid",
    )
    tools.r_grow(
        input="distill_hospitals_geol_grid",
        output="distill_hospitals_expanded_4c",
        radius=4,
    )
