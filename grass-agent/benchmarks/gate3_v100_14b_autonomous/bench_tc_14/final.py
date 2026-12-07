from grass.tools import Tools
tools = Tools()

# Clean the road network vector by removing duplicate line segments and snapping nodes
tools.v_clean(input="roadsmajor", output="bench_roads_clean", tool="rmdupl,snap", threshold="1")
