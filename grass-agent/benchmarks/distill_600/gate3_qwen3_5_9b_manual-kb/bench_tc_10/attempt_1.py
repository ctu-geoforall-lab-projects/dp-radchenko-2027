from grass.tools import Tools
tools = Tools()
tools.v_overlay(ainput="boundary_region", binput="geology", operator="and", output="bench_geology_clipped")
