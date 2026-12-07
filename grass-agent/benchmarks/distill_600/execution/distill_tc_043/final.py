from grass.tools import Tools
tools = Tools()

tools.v_select(
    ainput="geology",
    atype="area",
    binput="schools",
    btype="point",
    operator="intersects",
    output="distill_geology_with_schools",
    overwrite=True,
)
