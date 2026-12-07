from grass.tools import Tools
tools = Tools()
tools.v_overlay(ainput="geology", atype="auto", binput="boundary_region", btype="auto", operator="and", output="bench_geology_clipped")
