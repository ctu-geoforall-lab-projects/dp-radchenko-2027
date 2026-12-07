from grass.tools import Tools
tools = Tools()

# Overlay geology polygons with boundary_region polygon using intersection (operator "and")
tools.v_overlay(
    ainput="geology",
    binput="boundary_region",
    operator="and",
    output="bench_geology_clipped",
    atype="area",
    btype="area"
)
