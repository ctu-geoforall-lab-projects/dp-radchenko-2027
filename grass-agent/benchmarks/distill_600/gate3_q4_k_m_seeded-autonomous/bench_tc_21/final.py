from grass.tools import Tools

tools = Tools()

# Convert the lakes raster cells (CELL integer values 34300-43600) into
# vector area polygons. r.to.vect with type="area" extracts only area edges
# from the raster, so smooth corners (-s flag) are used to create true area
# polygons instead of line features.
tools.r_to_vect(
    input="lakes",
    output="bench_lakes_polygons",
    type="area",
    flags="s",
)
