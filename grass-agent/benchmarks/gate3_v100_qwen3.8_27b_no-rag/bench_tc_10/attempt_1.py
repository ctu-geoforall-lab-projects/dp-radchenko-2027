from grass.tools import Tools
tools = Tools()

tools.v_overlay(
    input="geology",
    overlay="boundary_region",
    operator="intersection",
    output="bench_geology_clipped"
)
