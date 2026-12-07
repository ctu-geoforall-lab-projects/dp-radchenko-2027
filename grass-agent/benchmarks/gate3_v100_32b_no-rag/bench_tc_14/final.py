from grass.tools import Tools
tools = Tools()

# Remove duplicate line segments from roadsmajor
tools.v_clean(input="roadsmajor", output="roadsmajor_cleaned", tool="rm_duplicates")

# Snap nodes of the cleaned road network with a 1-meter threshold
tools.v_snap(input="roadsmajor_cleaned", output="bench_roads_clean", snap="roadsmajor_cleaned", threshold="1")
