from grass.tools import Tools
tools = Tools()

# Inspect the road network vector
tools.describe_vector(map_name="roadsmajor")

# Get manual card for v.clean
tools.get_manual_card(module_name="v.clean")

# Clean the road network vector by removing duplicate line segments and snapping nodes
tools.v_clean(input="roadsmajor", output="bench_roads_clean", tool="rmdupl,snappoint", threshold="1")
