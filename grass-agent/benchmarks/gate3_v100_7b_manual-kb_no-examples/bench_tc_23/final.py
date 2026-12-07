from grass.tools import Tools
tools = Tools()

tools.r_fill_dir(
    input="elevation",
    output="bench_flow_direction",
    direction="flow_direction",
    format="grass"
)
