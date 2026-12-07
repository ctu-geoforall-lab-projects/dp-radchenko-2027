from grass.tools import Tools

tools = Tools()

tools.v_select(
    ainput="points_of_interest",
    atype="point",
    binput="boundary_region",
    btype="area",
    output="distill_poi_in_region",
    operator="within",
)
