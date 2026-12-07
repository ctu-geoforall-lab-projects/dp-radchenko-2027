from grass.tools import Tools
tools = Tools()
input_map = "geology"
overlay_map = "boundary_region"
output_map = "bench_geology_clipped"
tools.v_overlay(ainput=overlay_map, binput=input_map, operator="and", output=output_map)
