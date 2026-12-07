from grass.tools import Tools

tools = Tools()

# Convex hull around the hospital point features (2D input)
tools.v_hull(
    input="points_of_interest",
    layer="1",
    output="bench_hospitals_hull",
    overwrite=True,
)
