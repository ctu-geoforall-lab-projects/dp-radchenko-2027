from grass.tools import Tools
tools = Tools()

import grass.script

with grass.script.RegionManager():
    tools.g_region(raster="soils")
    tools.v_to_rast(input="census", type="area", use="cat", output="distill_census_soils_grid")
    tools.r_stats_zonal(base="distill_census_soils_grid", cover="elevation", method="average", output="distill_census_mean_elev_rast")
