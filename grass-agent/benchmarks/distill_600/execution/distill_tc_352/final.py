from grass.tools import Tools
tools = Tools()
import grass.script

with grass.script.RegionManager():
    tools.g_region(raster="geology")
    tools.r_stats_zonal(
        base="geology",
        cover="elevation_shade",
        method="average",
        output="distill_geol_mean_shade",
        overwrite=True,
    )
