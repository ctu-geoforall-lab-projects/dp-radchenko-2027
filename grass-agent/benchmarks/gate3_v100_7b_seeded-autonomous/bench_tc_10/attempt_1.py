from grass.tools import Tools
tools = Tools()

# Overlay the geology polygons with the boundary_region polygon and write the intersected areas to bench_geology_clipped
tools.v_overlay(ainput="boundary_region", ainput_layer="1", ainput_type="area", binput="geology", binput_layer="1", binput_type="area", operator="and", output="bench_geology_clipped", olayer="1,0,0", snap=1e-8)
