from grass.tools import Tools
tools = Tools()

# Import boundary.shp
tools.v_import(input="boundary.shp", output="boundary_import", extent="input", flags="o")

# Create a 50-meter buffer around the imported boundary
tools.r_buffer(input="boundary_import", output="boundary_buffer", distances=50, units="meters")

# Convert the buffer raster to a vector map
tools.r_to_vect(input="boundary_buffer", output="boundary_buffer_vector", type="area", flags="s")

# Calculate mean elevation for each buffered polygon
tools.v_rast_stats(map="boundary_buffer_vector", raster="elevation", column_prefix="elev", method="average")

# Rename the output vector map to bench_boundary_buffer
tools.g_rename(vector="boundary_buffer_vector,bench_boundary_buffer")
