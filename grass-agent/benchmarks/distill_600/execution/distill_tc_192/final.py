from grass.tools import Tools
import grass.script

tools = Tools()

with grass.script.RegionManager():
    tools.g_region(raster="basins")

    tools.r_to_vect(
        input="basins",
        output="basins_zones",
        type="area",
        column="basin_id",
        flags="v",
    )

    tools.v_rast_stats(
        map="basins_zones",
        raster="elevation",
        column_prefix="elev",
        method="median",
    )

    tools.v_to_rast(
        input="basins_zones",
        type="area",
        use="attr",
        attribute_column="elev_median",
        output="distill_basins_median_elev_grid",
    )
