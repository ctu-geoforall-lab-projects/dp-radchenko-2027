from grass.tools import Tools
tools = Tools()

# Step 1: Remove duplicate line segments from the road network
tools.v_clean(input="roadsmajor", tool="rmdupl", threshold=0, output="roads_no_duplicates")

# Step 2: Snap nodes in the cleaned road network with a 1-meter threshold
tools.v_clean(input="roads_no_duplicates", tool="snap", threshold=1, output="bench_roads_clean")
