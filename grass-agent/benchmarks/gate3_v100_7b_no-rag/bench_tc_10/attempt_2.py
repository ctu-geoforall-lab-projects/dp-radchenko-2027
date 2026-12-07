from grass.tools import Tools
tools = Tools()

tools.v_overlay(ainput="geology", blayer="boundary_region", output="bench_geology_clipped", type="auto")
