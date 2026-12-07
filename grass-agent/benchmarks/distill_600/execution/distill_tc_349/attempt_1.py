from grass.tools import Tools
import grass.script

tools = Tools()

tools.g_copy(vector="census,distill_census_elev_zonal", overwrite=True)

with grass.script.RegionManager():
    tools.g_region(raster="elevation")
    tools.v_rast_stats(
        map="distill_census_elev_zonal",
        raster="elevation",
        column_prefix="elev",
        method="minimum,maximum,average,stddev",
    )
