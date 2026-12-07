from grass.tools import Tools
tools = Tools()

# Clean the road network vector by removing duplicate line segments
tools.v_clean(input="roadsmajor", output="roadsmajor_clean", tool="rm_duplicates")

# Snap nodes with a 1-meter threshold
tools.v_snap(input="roadsmajor_clean", output="bench_roads_clean", snap="roadsmajor_clean", thresh="1", method="snap")
