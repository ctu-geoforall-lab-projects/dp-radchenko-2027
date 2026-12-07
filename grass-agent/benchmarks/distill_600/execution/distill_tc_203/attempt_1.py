from grass.tools import Tools
tools = Tools()

import io

rules = io.StringIO("1 thru 4 = 10\n5 thru 8 = 20\n* = NULL\nend\n")

tools.r_reclass(
    input="geology",
    output="distill_geology_two_tiers_null",
    rules=rules,
    title="Geology reclassified into two tiers with nulls",
    overwrite=True,
)

tools.r_neighbors(
    input="distill_geology_two_tiers_null",
    output="distill_geology_tiers_mode3x3",
    size=3,
    method="mode",
    overwrite=True,
)

tools.r_to_vect(
    input="distill_geology_tiers_mode3x3",
    output="distill_geology_tier_polygons",
    type="area",
    overwrite=True,
)
