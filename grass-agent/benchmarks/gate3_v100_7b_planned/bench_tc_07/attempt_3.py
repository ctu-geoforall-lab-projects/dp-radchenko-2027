from grass.tools import Tools
tools = Tools()

# Import boundary.shp
boundary = tools.v_import(input="boundary.shp", output="boundary")

# Create a 50-meter buffer around the boundary
buffered_boundary = tools.v_buffer(input=boundary, output="buffered_boundary", distance=50)

# Convert the buffered boundary to a raster
buffered_boundary_rast = tools.v_to_rast(input=buffered_boundary, output="buffered_boundary_rast", type="area", use="value")

# Calculate mean elevation for each buffered polygon
tools.r_stats(input=buffered_boundary_rast, raster="elevation", column_prefix="elev", method="average")

# Export the buffered polygons with statistics to bench_boundary_buffer
tools.v_export(input=buffered_boundary, output="bench_boundary_buffer")
