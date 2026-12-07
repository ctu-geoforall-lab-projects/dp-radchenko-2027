from grass.tools import Tools

tools = Tools()

tools.v_hull(
    input="points_of_interest",
    output="distill_poi_convex_hull",
    overwrite=True,
)
