from grass.tools import Tools
tools = Tools()

# Snapping nodes with a 1-meter threshold
tools.v_cleanup(input="roadsmajor", output="roadsnodes_snapped", threshold="1.0")

# Removing duplicate line segments
tools.v_clean(input="roadsnodes_snapped", output="bench_roads_clean", tool="rmdupl")
