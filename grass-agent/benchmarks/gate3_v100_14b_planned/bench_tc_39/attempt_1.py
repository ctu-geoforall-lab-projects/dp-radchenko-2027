from grass.tools import Tools
tools = Tools()

# Step 1: Convert the lakes raster to polygons
tools.r_to_vect(input="lakes", output="lakes_vector", type="area")

# Step 2: Create a 100-meter buffer around the lake polygons
tools.r_buffer(input="lakes_vector", output="bench_lake_buffer", distances=100, units="meters")

# Step 3: Rasterize the buffered polygons
tools.v_to_rast(input="bench_lake_buffer", output="bench_lake_buffer_raster", use="value", value=1)
