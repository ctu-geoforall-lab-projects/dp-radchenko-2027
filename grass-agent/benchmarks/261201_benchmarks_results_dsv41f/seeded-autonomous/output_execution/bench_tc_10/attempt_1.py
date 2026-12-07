from grass.tools import Tools

tools = Tools()

tools.v_overlay(
    ainput="geology",
    atype="auto",
    binput="boundary_region",
    btype="area",
    operator="and",
    output="bench_geology_clipped",
    olayer="1,0,0",
)
