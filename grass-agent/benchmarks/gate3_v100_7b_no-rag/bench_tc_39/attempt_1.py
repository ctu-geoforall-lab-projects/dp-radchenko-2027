from grass.tools import Tools
tools = Tools()

# Convert the lakes raster to polygons
tools.r_to_vect(input="lakes", output="lakes_poly", type="area")

# Create a 100-meter buffer around the lakes polygons
tools.v_buffer(input="lakes_poly", output="lakes_buffer", distance=100)

# Rasterize the buffer
tools.v_to_rast(input="lakes_buffer", output="bench_lake_buffer_raster", use="val", type="poly", null="0")

# Write the buffered polygons to bench_lake_buffer
tools.v_out_ogr(input="lakes_buffer", output="bench_lake_buffer", format="ESRI Shapefile")
