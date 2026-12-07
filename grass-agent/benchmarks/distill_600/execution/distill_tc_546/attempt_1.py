from grass.tools import Tools
tools = Tools()

import grass.script

with grass.script.RegionManager():
    tools.g_region(raster="soils")

    tools.r_to_vect(
        input="soils",
        output="soils_zones",
        type="area",
        column="soil_cat",
    )

    tools.v_rast_stats(
        map="soils_zones",
        raster="elevation",
        column_prefix="elev",
        method="median",
        type="area",
    )

    tools.v_to_rast(
        input="soils_zones",
        output="distill_soils_median_elev",
        use="attr",
        attribute_column="elev_median",
        type="area",
    )
