from grass.tools import Tools
tools = Tools()

import grass.script

with grass.script.RegionManager():
    tools.g_region(raster="elevation")

    # Convert hospital points to a raster (CELL, value=1) covering the full
    # computational region. Hospitals are concentrated in urban areas so
    # most cells remain NULL.
    tools.v_to_rast(
        input="hospitals",
        type="point",
        use="value",
        value=1,
        output="bench_hospitals_raster",
        overwrite=True,
    )

    # Minimum Euclidean distance (in map units = meters) from each cell to
    # the nearest hospital. The -m flag ensures true Euclidean geometry
    # using the current computational region, which matches the elevation
    # raster's 10 m resolution.
    tools.r_grow_distance(
        input="bench_hospitals_raster",
        distance="bench_distance",
        metric="euclidean",
        flags="m",
        overwrite=True,
    )
