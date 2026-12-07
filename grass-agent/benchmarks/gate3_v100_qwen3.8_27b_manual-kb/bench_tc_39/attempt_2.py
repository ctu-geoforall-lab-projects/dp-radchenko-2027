from grass.tools import Tools
tools = Tools()

# Step 1: Convert lakes raster to vector polygons
lakes_polygons = "lakes_polygons"
tools.r_to_vect(input="lakes", output=lakes_polygons, type="area")

# Step 2: Create 100-meter buffer around the polygons
tools.v_buffer(input=lakes_polygons, output="bench_lake_buffer", distance="100", units="meters")

# Step 3: Rasterize the buffered polygons
tools.v_to_rast(input="bench_lake_buffer", output="bench_lake_buffer_raster", type="area")
