from grass.tools import Tools
tools = Tools()

tools.r_fill_dir(
    input="elevation",
    output="bench_filled_elev",
    direction="bench_flow_direction"
)
