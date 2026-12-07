from grass.tools import Tools

tools = Tools()

# Convert lakes raster cells into vector polygons.
# r.to.vect -v uses raster values as categories (CELL map), which is what we want.
# The -s flag smooths corners of area features for a nicer-looking result.
tools.r_to_vect(
    input="lakes",
    output="bench_lakes_polygons",
    type="area",
    column="value",
    flags="sv",
)
