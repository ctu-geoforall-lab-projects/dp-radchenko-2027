from grass.tools import Tools
tools = Tools()

import io

rules = io.StringIO(
    "1 thru 15 = 100\n"
    "16 thru 30 = 200\n"
    "* = 300\n"
    "end\n"
)

tools.r_reclass(
    input="soils",
    output="distill_soils_three_tiers",
    rules=rules,
    overwrite=True,
)

tools.r_stats_zonal(
    base="distill_soils_three_tiers",
    cover="elevation",
    method="average",
    output="distill_soils_tier_mean_elev",
    overwrite=True,
)
