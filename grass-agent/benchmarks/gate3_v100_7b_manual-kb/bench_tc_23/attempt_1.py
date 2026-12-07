from grass.tools import Tools
tools = Tools()

tools.r_fill_dir(input="elevation", output="elevation_shade", direction="bench_flow_direction")
