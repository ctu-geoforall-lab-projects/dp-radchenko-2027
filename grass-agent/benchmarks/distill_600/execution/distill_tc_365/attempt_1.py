from grass.tools import Tools
import grass.script

tools = Tools()

tools.g_copy(vector="zipcodes,distill_zipcodes_shade_stats", overwrite=True)

with grass.script.RegionManager():
    tools.g_region(raster="elevation_shade")
    tools.v_rast_stats(
        map="distill_zipcodes_shade_stats",
        raster="elevation_shade",
        column_prefix="shd",
        method="minimum,maximum,average",
    )
