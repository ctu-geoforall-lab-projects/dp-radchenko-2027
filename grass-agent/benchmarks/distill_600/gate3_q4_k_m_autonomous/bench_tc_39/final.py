from grass.tools import Tools
tools = Tools()

# Convert the lakes raster (CELL) to area (polygon) features.
# r.to.vect fuses adjacent cells by default, so -s splits them into separate areas.
tools.r_to_vect(
    input="lakes",
    output="bench_lake_buffer_tmp",
    type="area",
    flags="s",
)

# Create a 100 m buffer around the lake polygons.
tools.v_buffer(
    input="bench_lake_buffer_tmp",
    output="bench_lake_buffer",
    distance=100,
)

# Rasterize the buffered polygon area back to a raster map.
# -a attribute = constant value (CELL) mode, using column "value" from v.buffer
tools.v_to_rast(
    input="bench_lake_buffer",
    output="bench_lake_buffer_raster",
    use="attr",
    attribute_column="value",
)
