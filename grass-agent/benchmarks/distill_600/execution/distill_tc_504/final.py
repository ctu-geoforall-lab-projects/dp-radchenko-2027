import io
import grass.script
from grass.tools import Tools

tools = Tools()

with grass.script.RegionManager():
    tools.g_region(raster="elevation")

    rules = io.StringIO("0:85:1:1\n85:125:2:2\n125:200:3:3\n")
    tools.r_recode(
        input="elevation",
        output="distill_elev_3tier_classes",
        rules=rules,
    )

    tools.r_stats_zonal(
        base="distill_elev_3tier_classes",
        cover="soils",
        method="average",
        output="distill_elev_3tier_mean_soils",
    )
