from grass.tools import Tools
tools = Tools()

# Clean the road network vector by removing duplicate line segments
tools.v_clean(input="roadsmajor", output="roadsmajor_clean", tool="rmdupl", threshold=0)

# Snap nodes with a 1-meter threshold
tools.v_clean(input="roadsmajor_clean", output="bench_roads_clean", tool="snap", threshold=1)
