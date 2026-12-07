from grass.tools import Tools
tools = Tools()

tools.r_to_vect(
    input="landuse",
    output="distill_landuse_smooth_polys",
    type="area",
    flags="s",
)
