from grass.tools import Tools
tools = Tools()

# Step 1: Create a convex hull around the hospital points
tools.v_hull(input="hospitals", output="bench_hospitals_hull")
