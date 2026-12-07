from grass.tools import Tools
tools = Tools()
tools.v_overlay(
    ainput="geology",
    binput="boundary_region",
    operator="and",
    output="bench_geology_clipped",
)
