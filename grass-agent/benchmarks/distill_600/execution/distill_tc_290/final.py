from grass.tools import Tools

tools = Tools()

tools.v_select(
    ainput="geology",
    atype="area",
    binput="roadsmajor",
    btype="line",
    operator="intersects",
    output="distill_geology_crossed_by_roads",
    overwrite=True,
)
