from grass.tools import Tools

tools = Tools()

# Lakes (CELL) -> area polygons (smooth corners by default)
tools.r_to_vect(
    input="lakes",
    output="bench_lakes_polygons",
    type="area",
    flags="s",
    overwrite=True,
)
