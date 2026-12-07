from grass.tools import Tools
tools = Tools()

tools.v_clip(input="geology", clip="boundary_region", output="bench_geology_clipped")
