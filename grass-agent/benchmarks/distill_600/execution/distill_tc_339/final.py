from grass.tools import Tools
tools = Tools()

import grass.script

with grass.script.RegionManager():
    tools.g_region(raster="elevation")

    tools.v_to_rast(
        input="railroads",
        type="line",
        use="value",
        value=1,
        output="distill_railroads_grid_10m",
        overwrite=True,
    )

    tools.r_grow_distance(
        input="distill_railroads_grid_10m",
        distance="distill_railroads_proximity_10m",
        metric="euclidean",
        flags="m",
        overwrite=True,
    )
