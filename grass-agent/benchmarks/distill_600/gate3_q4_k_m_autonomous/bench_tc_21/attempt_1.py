from grass.tools import Tools

tools = Tools()

# The lakes raster (CELL) contains 105 non-NULL cells (area pixels)
# and no NULL cells. r.to.vect converts area (CELL) cells into polygon
# features by default, so the -s flag is not needed.
tools.r_to_vect(
    input="lakes",
    output="bench_lakes_polygons",
    type="area",
    column="value",
    flags="v",
)
