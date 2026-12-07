from grass.tools import Tools
import grass.script

tools = Tools()

with grass.script.RegionManager():
    tools.g_region(raster="elevation")

    tools.r_watershed(
        elevation="elevation",
        basin="distill_basins_thresh_4500",
        threshold=4500,
    )

    tools.r_to_vect(
        input="distill_basins_thresh_4500",
        output="distill_basins_4500_vect",
        type="area",
        flags="s",
    )

    tools.v_rast_stats(
        map="distill_basins_4500_vect",
        raster="elevation",
        column_prefix="elev",
        method="number,minimum,maximum,range,average,stddev,variance,coeff_var,sum",
        type="area",
    )
