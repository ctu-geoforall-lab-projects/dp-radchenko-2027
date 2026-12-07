from grass.tools import Tools
import grass.script

tools = Tools()

with grass.script.RegionManager():
    tools.g_region(raster="soils")

    tools.v_to_rast(
        input="zipcodes",
        type="area",
        layer="1",
        use="cat",
        output="distill_zipcodes_on_soils_grid",
    )

    tools.r_stats_zonal(
        base="distill_zipcodes_on_soils_grid",
        cover="elevation",
        method="average",
        output="distill_zipcodes_soils_mean_elev",
    )
