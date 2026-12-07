from grass.tools import Tools
tools = Tools()

tools.v_hull(input="schools", output="distill_schools_convex_hull", flags="f")
