from grass.tools import Tools
tools = Tools()

# Step 1: Convert the lakes raster to vector polygons
lake_polygons = "lakes_polygons"
tools.r_to_vect(
    input="lakes",
    output=lake_polygons,
    type="area"
)

# Step 2: Create a 100-meter buffer around the polygons
buffered_polygons = "bench_lake_buffer"
tools.v_buffer(
    input=lake_polygons,
    output=buffered_polygons,
    type="area",
    distance=100.0
)

# Step 3: Rasterize the buffered polygons
buffered_raster = "bench_lake_buffer_raster"
tools.v_to_rast(
    input=buffered_polygons,
    output=buffered_raster,
    use="cat",
    values=1
)
