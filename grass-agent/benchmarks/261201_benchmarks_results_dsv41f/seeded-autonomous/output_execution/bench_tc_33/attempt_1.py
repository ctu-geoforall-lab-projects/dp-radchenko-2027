from grass.tools import Tools
tools = Tools()

import grass.script

with grass.script.RegionManager():
    tools.g_region(raster="elevation")
    tools.v_to_rast(
        input="hospitals",
        type="point",
        output="bench_hospitals_raster",
        use="value",
        value=1,
        overwrite=True,
    )
    tools.r_grow_distance(
        input="bench_hospitals_raster",
        distance="bench_distance",
        metric="euclidean",
        overwrite=True,
    )
