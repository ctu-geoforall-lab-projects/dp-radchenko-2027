from grass.tools import Tools
tools = Tools()

# Step 1: Create a convex hull around the hospital points and write it to bench_hospitals_hull
tools.v_hull(input="hospitals", output="bench_hospitals_hull", flags="r")
