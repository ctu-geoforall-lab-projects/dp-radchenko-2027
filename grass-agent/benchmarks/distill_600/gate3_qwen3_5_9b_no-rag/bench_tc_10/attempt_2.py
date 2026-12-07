from grass.tools import Tools
import grass.script

tools = Tools()

# Set region to the boundary_region vector extent to ensure clipping matches the dataset bounds
with grass.script.RegionManager():
    tools.g_region(map="boundary_region")

# Use v.overlay to intersect geology polygons with boundary_region polygon.
# The result is written to bench_geology_clipped.
tools.v_overlay(
    ainput="geology",
    alayer="geometry",
    atype="polygon",
    binput="boundary_region",
    blayer="geometry",
    btype="polygon",
    olayer="geometry",
    operator="intersect",
    output="bench_geology_clipped"
)
