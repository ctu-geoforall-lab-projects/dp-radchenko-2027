from grass.tools import Tools
tools = Tools()

# Generate the convex hull around the hospital points
tools.v_hull(input="hospitals", output="bench_hospitals_hull")
