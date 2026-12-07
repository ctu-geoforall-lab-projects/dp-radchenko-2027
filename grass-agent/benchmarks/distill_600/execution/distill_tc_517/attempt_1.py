from grass.tools import Tools
import grass.script

tools = Tools()

tools.g_copy(vector="geology,distill_geology_with_elev_stats", overwrite=True)

with grass.script.RegionManager():
    tools.g_region(raster="elevation")
    tools.v_rast_stats(
        map="distill_geology_with_elev_stats",
        raster="elevation",
        column_prefix="el",
        method=["average", "minimum", "maximum"],
    )
