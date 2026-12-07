from grass.tools import Tools
tools = Tools()

# Overlay geology polygons with boundary_region polygon
tools.v_overlay(
    ainput='boundary_region',
    binput='geology',
    operator='and',
    output='bench_geology_clipped'
)
