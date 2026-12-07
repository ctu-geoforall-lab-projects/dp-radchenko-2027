from grass.tools import Tools

tools = Tools()

# geology is a polygon (area) map; boundary_region is also an area map.
# v.overlay fuses (clips/intersects) the two area maps by default.
tools.v_overlay(
    ainput="geology",
    alayer="1",
    atype="area",
    binput="boundary_region",
    blayer="1",
    btype="area",
    operator="and",
    output="bench_geology_clipped",
)
