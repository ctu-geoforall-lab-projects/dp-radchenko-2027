from grass.tools import Tools
tools = Tools()

# Inspect the vector maps to understand their structure
tools.describe_vector(map_name="geology")
tools.describe_vector(map_name="boundary_region")

# Overlay the geology polygons with the boundary_region polygon
tools.v_intersection(a_input="geology", b_input="boundary_region", output="bench_geology_clipped", operator="and")
