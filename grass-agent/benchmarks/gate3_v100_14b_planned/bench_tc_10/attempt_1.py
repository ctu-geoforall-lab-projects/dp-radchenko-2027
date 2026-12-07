from grass.tools import Tools
tools = Tools()

# Perform the v.overlay operation to clip geology polygons with the boundary_region polygon
tools.v_overlay(
    ainput="geology",
    binput="boundary_region",
    operator="and",
    output="bench_geology_clipped"
)
