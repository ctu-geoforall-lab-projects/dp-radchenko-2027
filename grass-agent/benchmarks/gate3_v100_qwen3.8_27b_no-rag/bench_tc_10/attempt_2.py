from grass.tools import Tools
tools = Tools()

tools.v_overlay(
    ainput="geology",
    binput="boundary_region",
    operator="intersection",
    output="bench_geology_clipped"
)
