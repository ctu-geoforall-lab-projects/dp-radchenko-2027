from grass.tools import Tools
import io

tools = Tools()

# Reclassify basins: 1-10 -> 10, 11-20 -> 20, everything else -> NULL
reclass_rules = io.StringIO(
    "1 thru 10 = 10\n"
    "11 thru 20 = 20\n"
    "* = NULL\n"
)

tools.r_reclass(
    input="basins",
    output="distill_basins_two_valid_tiers",
    rules=reclass_rules,
    title="Basins reclassified into two valid tiers",
)

# Average elevation within each of the two tiers
tools.r_stats_zonal(
    base="distill_basins_two_valid_tiers",
    cover="elevation",
    method="average",
    output="distill_basins_tier_mean_elev",
)
