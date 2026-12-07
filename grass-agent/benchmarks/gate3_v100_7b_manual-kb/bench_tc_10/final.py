from grass.tools import Tools
tools = Tools()

# Step 1: Overlay geology polygons with boundary_region polygon
tools.v_overlay(ainput="geology", binput="boundary_region", operator="and", output="bench_geology_clipped")
