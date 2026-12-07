from grass.tools import Tools
tools = Tools()

import grass.script

tools.g_copy(vector="zipcodes,distill_zipcodes_slope_zonal")

tools.r_slope_aspect(
    elevation="elevation",
    slope="distill_slope_deg_for_zips",
    format="degrees",
)

with grass.script.RegionManager():
    tools.g_region(raster="distill_slope_deg_for_zips")
    tools.v_rast_stats(
        map="distill_zipcodes_slope_zonal",
        raster="distill_slope_deg_for_zips",
        column_prefix="slp",
    )
