from grass.tools import Tools

tools = Tools()

# Convert the lakes raster (CELL) to area polygons.
# r.to.vect fuses adjacent cells by default, so areas are merged into a single
# multipart polygon covering all lake pixels. The -s flag smooths corners for
# nicer buffer geometry later on.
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
# -a: attribute table -> raster value = column 1 (area ID)
# -v: vector categories -> raster value = category value
tools.v_to_rast(
    input="bench_lake_buffer",
    output="bench_lake_buffer_raster",
    use="value",
    type="area",
    attribute_column="1",
    overwrite=True,
)
