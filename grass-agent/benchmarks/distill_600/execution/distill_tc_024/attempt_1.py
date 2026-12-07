from grass.tools import Tools

tools = Tools()

tools.r_neighbors(
    input="elevation",
    output="distill_elev_min_3x3",
    size=3,
    method="minimum",
)

tools.r_neighbors(
    input="elevation",
    output="distill_elev_max_3x3",
    size=3,
    method="maximum",
)

tools.r_mapcalc(
    expression="distill_relative_relief_ratio = (distill_elev_max_3x3 - distill_elev_min_3x3) / elevation",
)
