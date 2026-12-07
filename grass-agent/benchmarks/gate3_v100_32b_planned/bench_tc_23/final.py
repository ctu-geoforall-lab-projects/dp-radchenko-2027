from grass.tools import Tools
tools = Tools()
tools.r_fill_dir(input="elevation", output="depressionless_elevation", direction="bench_flow_direction", format="grass")
