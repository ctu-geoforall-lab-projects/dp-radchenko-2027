from grass.tools import Tools
import grass.script

tools = Tools()

with grass.script.RegionManager():
    tools.g_region(raster="elevation")

    tools.r_watershed(
        elevation="elevation",
        basin="distill_subbasins_4k_rast",
        threshold=4000,
    )

    tools.r_to_vect(
        input="distill_subbasins_4k_rast",
        output="distill_subbasins_4k_vect",
        type="area",
        flags="sv",
    )

    tools.v_rast_stats(
        map="distill_subbasins_4k_vect",
        raster="elevation",
        column_prefix="elev",
        method=["minimum", "maximum", "average"],
        type="area",
        flags="c",
    )
