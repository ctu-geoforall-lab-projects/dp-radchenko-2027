from grass.tools import Tools
tools = Tools()

# Inspect the hospitals vector map
describe_vector(map_name="hospitals")

# Get the manual card for v.hull
get_manual_card(module_name="v_hull")

# Generate the convex hull around the hospital points
tools.v_hull(input="hospitals", output="bench_hospitals_hull")
