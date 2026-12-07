from grass.tools import Tools
tools = Tools()

# Import the boundary shapefile
tools.v_import(input="boundary.shp", output="boundary_vector")

# Create a 50-meter buffer around the boundary vector
tools.v_buffer(input="boundary_vector", output="boundary_buffer", distances=50, units="meters")

# Convert the buffered boundary to a raster
tools.v_to_vect(input="boundary_buffer", output="boundary_buffer_raster", type="area")

# Calculate mean elevation for each buffered polygon
tools.v_rast_stats(map="boundary_buffer", raster="elevation", column_prefix="elev", method="average")

# Rename the output to bench_boundary_buffer
tools.g_rename(vector="boundary_buffer", name="bench_boundary_buffer")
