from grass.tools import Tools
tools = Tools()

# Convert the lakes raster to area polygons (CELL categories)
tools.r_to_vect(input="lakes", output="bench_lake_polygons", type="area")

# Create a 100-meter buffer around the lake polygons
tools.r_buffer(
    input="bench_lake_polygons",
    output="bench_lake_buffer",
    distances=100,
    units="meters",
)

# Rasterize the buffered polygon areas
tools.v_to_rast(
    input="bench_lake_buffer",
    output="bench_lake_buffer_raster",
    use="value",
    value=1,
)
