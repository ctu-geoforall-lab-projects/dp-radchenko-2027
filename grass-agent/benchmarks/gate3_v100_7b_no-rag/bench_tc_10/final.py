from grass.tools import Tools
tools = Tools()

tools.v_overlay(a_input="geology", b_input="boundary_region", output="bench_geology_clipped", type="auto")
