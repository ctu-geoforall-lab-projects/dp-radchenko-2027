from grass.tools import Tools

tools = Tools()

# The lakes raster (CELL) contains NULL cells and constant values across most of
# the region, with only a few isolated lake polygons remaining. r.to.vect with the
# default method="area" extracts these remaining lake polygons into vector area
# features.
tools.r_to_vect(
    input="lakes",
    output="bench_lakes_polygons",
    type="area",
)
