from grass.tools import Tools

tools = Tools()

# Compute the convex hull around all hospital points.
# (hospitals@PERMANENT is a 2D point map: points=160, is_3d=False, so no -f needed)
tools.v_hull(
    input="hospitals",
    output="bench_hospitals_hull",
    overwrite=True,
)
