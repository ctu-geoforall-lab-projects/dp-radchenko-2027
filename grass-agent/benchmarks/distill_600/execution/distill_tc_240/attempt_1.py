from grass.tools import Tools

tools = Tools()

tools.v_hull(input="hospitals", output="distill_hospitals_convex_hull")
