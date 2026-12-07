from grass.tools import Tools
tools = Tools()

# Clip geology polygons (A) with the boundary_region polygon (B).
# The "and" operator performs a simple clip and keeps the A attributes
# (olayer="1,0,0" merges the attribute table of the A input into layer 1).
tools.v_overlay(
    ainput="geology",
    alayer="1",
    atype="area",
    binput="boundary_region",
    blayer="1",
    btype="area",
    operator="and",
    output="bench_geology_clipped",
    olayer="1,0,0",
    snap=1e-8,
    overwrite=True,
)
