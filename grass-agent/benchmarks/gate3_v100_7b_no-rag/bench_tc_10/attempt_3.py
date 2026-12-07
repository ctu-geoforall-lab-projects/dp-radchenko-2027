from grass.tools import Tools
tools = Tools()

tools.v_overlay(ainput="geology", alayer="boundary_region", output="bench_geology_clipped", operator="and")
