from grass.tools import Tools
tools = Tools()

tools.r_mapcalc(expression="distill_elev_above_135m = if(elevation > 135, 1, null())")

tools.r_clump(
    input="distill_elev_above_135m",
    output="distill_elev_above_135m_clumps",
    flags="d",
)

tools.r_to_vect(
    input="distill_elev_above_135m_clumps",
    output="distill_elev_above_135m_polys",
    type="area",
    column="value",
)
