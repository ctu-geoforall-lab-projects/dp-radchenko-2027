from grass.tools import Tools

tools = Tools()

# Convex hull around the hospital point features (2D)
tools.v_hull(
    input="hospitals",
    output="bench_hospitals_hull",
    overwrite=True,
)
