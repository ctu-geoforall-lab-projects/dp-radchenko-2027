from grass.tools import Tools

tools = Tools()

# Convex hull (envelope) around the hospital point features.
# v.hull fuses all input points into a single convex hull surface.
tools.v_hull(input="hospitals", output="bench_hospitals_hull")
