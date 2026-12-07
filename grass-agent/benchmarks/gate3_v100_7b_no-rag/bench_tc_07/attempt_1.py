from grass.tools import Tools
tools = Tools()

# Import boundary.shp
tools.v_import(input="boundary.shp", output="boundary_vector")

# Create a 50-meter buffer around the boundary vector
tools.v_buffer(input="boundary_vector", output="boundary_buffer", distance="50")

# Calculate mean elevation for each buffered polygon
tools.v_rast_stats(input="boundary_buffer", raster="elevation", output="bench_boundary_buffer", column_prefix="elevation_")

# Clean up intermediate vector layer
tools.v_cleanup(input="boundary_buffer", output="bench_boundary_buffer")
