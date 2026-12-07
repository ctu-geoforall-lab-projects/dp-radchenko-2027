from grass.tools import Tools

tools = Tools()

# Convert the lakes raster (CELL) to area polygons.
# r.to.vect type=area extracts only area edges from a raster input,
# so it fuses adjacent lake cells into single fused polygons.
tools.r_to_vect(
    input="lakes",
    output="bench_lake_buffer",
    type="area",
)

# Create a 100 m buffer around the lake polygons.
tools.v_buffer(
    input="bench_lake_buffer",
    output="bench_lake_buffer_tmp",
    distance=100,
)

# Rasterize the buffered polygons back to a raster map.
tools.v_to_rast(
    input="bench_lake_buffer_tmp",
    output="bench_lake_buffer_raster",
    use="value",
    value=1,
)
