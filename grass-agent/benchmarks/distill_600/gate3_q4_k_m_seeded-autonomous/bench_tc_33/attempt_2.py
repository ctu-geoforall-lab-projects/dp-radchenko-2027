from grass.tools import Tools
tools = Tools()

import grass.script

with grass.script.RegionManager():
    tools.g_region(raster="elevation")

    # Convert hospital points to a raster (CELL) covering the entire region,
    # using the "value" column which contains category IDs.
    tools.v_to_rast(
        input="hospitals",
        type="point",
        use="attribute_column",
        attribute_column="cat",
        output="bench_hospitals_raster",
        overwrite=True,
    )

    # Euclidean distance (metric="euclidean") from each cell to the nearest
    # hospital.
    tools.r_grow_distance(
        input="bench_hospitals_raster",
        distance="bench_distance",
        metric="euclidean",
        flags="m",
        overwrite=True,
    )
