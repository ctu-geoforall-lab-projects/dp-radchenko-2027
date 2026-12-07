from grass.tools import Tools
tools = Tools()

# Step 1: Import boundary.shp
tools.v_import(input="boundary.shp", output="boundary")

# Step 2: Create a 50-meter buffer around the boundary polygons
tools.v_buffer(input="boundary", output="boundary_buffer", distance=50, type="area", flags="t")

# Step 3: Convert FCELL elevation to CELL (integer) since r_statistics requires integer maps
tools.r_mapcalc(expression="elevation_cell = int(elevation * 100)")

# Step 4: Calculate mean elevation for each buffered polygon and write to bench_boundary_buffer
tools.r_statistics(base="elevation_cell", cover="boundary_buffer", output="bench_boundary_buffer", method="average")
