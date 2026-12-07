from grass.tools import Tools
tools = Tools()

# Select geology polygons intersected by railroad lines
tools.v_select(
    ainput="geology",
    atype="area",
    binput="railroads",
    btype="line",
    operator="intersects",
    output="distill_geology_crossed_by_rail",
)
