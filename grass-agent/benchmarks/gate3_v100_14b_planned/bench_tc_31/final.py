from grass.tools import Tools
tools = Tools()

# Create a convex hull around hospital points
tools.v_hull(
    input="hospitals",
    output="bench_hospitals_hull"
)
