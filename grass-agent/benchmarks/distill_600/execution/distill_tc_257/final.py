from grass.tools import Tools
import grass.script

tools = Tools()

with grass.script.RegionManager():
    tools.g_region(raster="elevation_shade")
    tools.g_copy(vector="census,distill_census_shade_zonal")
    tools.v_rast_stats(
        map="distill_census_shade_zonal",
        raster="elevation_shade",
        column_prefix="shd",
        method=["minimum", "maximum", "average"],
        type="area",
    )
