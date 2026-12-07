from grass.tools import Tools
tools = Tools()

# Import boundary.shp
tools.v_import(input="boundary.shp", output="boundary_imported")

# Create a 50-meter buffer around the imported vector
tools.v_buffer(input="boundary_imported", output="boundary_buffered", distance=50)

# Convert the buffered vector to a raster
tools.v_to_rast(input="boundary_buffered", output="boundary_buffered_rast", type="area", use="val")

# Calculate mean elevation for each buffered polygon
tools.zonal_stats(input="boundary_buffered_rast", output="bench_boundary_buffer", raster="elevation", method="average")
