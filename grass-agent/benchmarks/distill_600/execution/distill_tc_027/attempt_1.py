from grass.tools import Tools
tools = Tools()

import io

rules = io.StringIO("*:80:1\n80:120:2\n120:*:3\n")
tools.r_recode(
    input="elevation",
    output="distill_elev_zones_3",
    rules=rules,
    overwrite=True,
)
tools.r_stats_zonal(
    base="distill_elev_zones_3",
    cover="elevation_shade",
    method="average",
    output="distill_zone_mean_shade",
    overwrite=True,
)
