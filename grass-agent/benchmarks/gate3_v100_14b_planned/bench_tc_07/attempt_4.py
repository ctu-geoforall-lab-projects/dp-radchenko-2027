from grass.tools import Tools
tools = Tools()

# Import the boundary shapefile
tools.v_import(input="boundary.shp", output="boundary_vector")

# Create a 50-meter buffer around the boundary vector
tools.v_buffer(input="boundary_vector", output="boundary_buffer", distance=50)

# Ensure the vector map has a database table
tools.v_db_addtable(map="boundary_buffer")

# Calculate mean elevation for each buffered polygon
tools.v_rast_stats(map="boundary_buffer", raster="elevation", column_prefix="elev", method="average")

# Rename the output to bench_boundary_buffer
tools.g_rename(vector={"from": "boundary_buffer", "to": "bench_boundary_buffer"})
