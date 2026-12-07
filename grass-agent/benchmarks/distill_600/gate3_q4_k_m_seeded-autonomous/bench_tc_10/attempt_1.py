from grass.tools import Tools

tools = Tools()

# Overlay geology polygons (areas) with boundary_region polygon (area)
tools.v_overlay(
    ainput="geology",
    binput="boundary_region",
    operator="and",
    output="bench_geology_clipped",
    overwrite=True,
)
