from grass.tools import Tools
import grass.script

tools = Tools()

# Rasterize hospitals: all 160 points -> value 1, aligned to the elevation grid
with grass.script.RegionManager():
    tools.g_region(raster="elevation")
    tools.v_to_rast(
        input="hospitals",
        type="point",
        use="value",
        value=1,
        output="bench_hospitals_raster",
    )

    # Euclidean distance from every cell to the nearest hospital cell
    tools.r_grow_distance(
        input="bench_hospitals_raster",
        distance="bench_distance",
        metric="euclidean",
    )
