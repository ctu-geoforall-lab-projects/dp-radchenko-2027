from grass.tools import Tools

tools = Tools()

# Lakes is a raster (CELL) map; its non-NULL cells are converted into
# area (polygon) features in the output vector map.
tools.r_to_vect(
    input="lakes",
    output="bench_lakes_polygons",
    type="area",
)
