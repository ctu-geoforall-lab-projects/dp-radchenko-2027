from grass.tools import Tools

tools = Tools()

# Overlay geology (area A) with boundary_region (area B), keeping only the
# intersected areas. The -t flag transfers categories from both input maps.
tools.v_overlay(
    ainput="geology",
    binput="boundary_region",
    operator="and",
    output="bench_geology_clipped",
    olayer="1,0,0",
    flags="t",
)
