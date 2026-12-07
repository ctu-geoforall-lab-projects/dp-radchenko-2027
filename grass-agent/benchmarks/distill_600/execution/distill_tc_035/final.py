from grass.tools import Tools
tools = Tools()

# Delaunay triangulation from hospital points
tools.v_delaunay(input="hospitals", output="distill_hospitals_delaunay")
