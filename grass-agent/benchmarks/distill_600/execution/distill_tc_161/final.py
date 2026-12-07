from grass.tools import Tools
tools = Tools()
import grass.script

with grass.script.RegionManager():
    tools.g_region(raster="landuse")
    tools.r_stats_zonal(base="landuse", cover="elevation", method="max", output="distill_landuse_max_elev_rast")
