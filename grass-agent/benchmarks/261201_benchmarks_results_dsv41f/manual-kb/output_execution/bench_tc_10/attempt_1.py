from grass.tools import Tools
tools = Tools()

tools.v_overlay(
    ainput="geology",
    atype="area",
    binput="boundary_region",
    btype="area",
    operator="and",
    output="bench_geology_clipped",
    overwrite=True,
)
