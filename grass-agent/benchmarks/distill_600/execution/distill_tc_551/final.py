from grass.tools import Tools
import grass.script

tools = Tools()

tools.g_copy(vector="census,distill_census_relief_stats")

with grass.script.RegionManager():
    tools.g_region(raster="elevation_shade")
    tools.v_rast_stats(
        map="distill_census_relief_stats",
        type="area",
        raster="elevation_shade",
        column_prefix="shd",
        method=["average", "minimum", "maximum", "stddev"],
    )
