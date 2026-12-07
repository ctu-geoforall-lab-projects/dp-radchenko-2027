from grass.tools import Tools
tools = Tools()

# Convex hull enclosing all points_of_interest features (2D point layer, 1090 points)
tools.v_hull(
    input="points_of_interest",
    output="distill_poi_convex_enclosure",
    layer="1",
    overwrite=True,
)
