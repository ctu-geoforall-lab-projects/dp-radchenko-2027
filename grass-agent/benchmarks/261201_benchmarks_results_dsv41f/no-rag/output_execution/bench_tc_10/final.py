from grass.tools import Tools
tools = Tools()

tools.v_overlay(
    ainput="geology",
    atype="area",
    binput="boundary_region",
    btype="area",
    output="bench_geology_clipped",
    operator="and",
)
