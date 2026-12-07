from grass.tools import Tools
tools = Tools()

# Convert the lakes raster (CELL, values=1) to area (polygon) features.
# r.to.vect fuses adjacent cells by default, so areas touching along a single
# cell edge are merged into a single polygon.
tools.r_to_vect(
    input="lakes",
    output="bench_lake_buffer_tmp",
    type="area",
    column="value",
    flags="s",
)

# Create a 100 m buffer around the lake polygons. v.buffer fuses overlapping
# buffers by default, so areas touching along a single buffer edge are merged.
tools.v_buffer(
    input="bench_lake_buffer_tmp",
    output="bench_lake_buffer",
    type="area",
    distance=100,
)

# Rasterize the buffered polygon area using the current region (10 m res).
# The -v flag transfers category values, keeping the fused polygons intact.
tools.v_to_rast(
    input="bench_lake_buffer",
    output="bench_lake_buffer_raster",
    use="cat",
    type="area",
)
