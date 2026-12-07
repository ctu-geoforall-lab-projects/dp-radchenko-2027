from grass.tools import Tools
tools = Tools()

# Step 1: Convert the lakes raster to vector polygons (areas)
tools.r_to_vect(input="lakes", output="lakes_polygons", type="area")

# Step 2: Create a 100-meter buffer around the lake polygons
tools.v_buffer(input="lakes_polygons", output="bench_lake_buffer", distance=100)

# Step 3: Rasterize the buffered polygons into a raster map
tools.v_to_rast(input="bench_lake_buffer", output="bench_lake_buffer_raster", type="area", use="value", value=1)
