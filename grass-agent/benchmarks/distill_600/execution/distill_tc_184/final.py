from grass.tools import Tools

tools = Tools()

# Convert the lakes raster (CELL) into vector polygons, one per water body.
# The -s flag smooths the raster-derived polygon corners and
# the -v flag keeps the raster values as vector category values.
tools.r_to_vect(
    input="lakes",
    output="distill_lakes_vector_polygons",
    type="area",
    column="value",
    flags="sv",
)
