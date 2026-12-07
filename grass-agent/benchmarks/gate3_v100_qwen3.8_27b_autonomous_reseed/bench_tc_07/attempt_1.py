from grass.tools import Tools
tools = Tools()

# Step 1: Import boundary.shp
tools.v_import(input="boundary.shp", output="boundary")

# Step 2: Create a 50-meter buffer around the boundary polygons
tools.v_buffer(input="boundary", output="boundary_buffer", distance=50, type="area", flags="-t")

# Step 3: Calculate mean elevation for each buffered polygon and write to bench_boundary_buffer
tools.r_statistics(input="elevation", map="boundary_buffer", output="bench_boundary_buffer", output_type="area", columns="mean")
