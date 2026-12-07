from grass.tools import Tools
tools = Tools()

# Overlay the geology polygons with the boundary_region polygon and write the intersected areas to bench_geology_clipped
tools.v_overlay(ainput="boundary_region", alayer="1", atype="area", binput="geology", blayer="1", btype="area", operator="and", output="bench_geology_clipped", olayer="1,0,0", snap=1e-8)
