from grass.tools import Tools
tools = Tools()

# Inspect the hospitals vector map to verify its columns and geometry
hospitals_info = tools.describe_vector(map_name="hospitals")

# Create a convex hull around the hospital points
tools.v_hull(input="hospitals", output="bench_hospitals_hull")
