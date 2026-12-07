from grass.tools import Tools

tools = Tools()

# Convex hull (area) around the hospital point features.
# Hospitals are points (102), so v.hull fuses them into a single convex hull area.
tools.v_hull(input="hospitals", output="bench_hospitals_hull")
