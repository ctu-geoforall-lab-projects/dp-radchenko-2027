from grass.tools import Tools

tools = Tools()

# Compute the convex hull around all school point features
tools.v_hull(
    input="schools",
    output="distill_schools_hull",
    overwrite=True,
)
