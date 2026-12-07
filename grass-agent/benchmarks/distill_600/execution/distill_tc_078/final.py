from grass.tools import Tools

tools = Tools()

# Soils is a CELL raster (values 18683-46555), so the -v flag can be used to
# carry the actual raster category values into the vector attribute table.
# -s smooths corners for better-looking area polygons.
tools.r_to_vect(
    input="soils",
    output="distill_soils_vector_polys",
    type="area",
    column="value",
    flags="sv",
)
# note: map name "distill_soils_vector_polys" is new output; source raster is "soils"
# (closest available dataset map to a soils-category raster).
