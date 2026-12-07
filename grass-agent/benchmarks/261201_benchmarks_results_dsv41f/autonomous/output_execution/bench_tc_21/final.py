from grass.tools import Tools

tools = Tools()

tools.r_to_vect(
    input="lakes",
    output="bench_lakes_polygons",
    type="area",
    flags="sv",
    column="value",
    overwrite=True,
)
