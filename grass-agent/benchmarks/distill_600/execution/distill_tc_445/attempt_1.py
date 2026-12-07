from grass.tools import Tools
tools = Tools()

import grass.script

with grass.script.RegionManager():
    tools.g_region(raster="elevation")
    tools.r_slope_aspect(
        elevation="elevation",
        slope="distill_slope_for_census",
        format="degrees",
    )
    tools.g_copy(vector="census,distill_census_slope_zonal")
    tools.v_rast_stats(
        map="distill_census_slope_zonal",
        raster="distill_slope_for_census",
        column_prefix="slp",
        type="area",
    )
