from grass.tools import Tools
tools = Tools()

# Overlay the geology polygons with the boundary_region polygon
tools.v_overlay(
    ainput="geology",
    binput="boundary_region",
    operator="and",
    output="bench_geology_clipped",
    olayer="1,0,0",
    snap=1e-8
)
