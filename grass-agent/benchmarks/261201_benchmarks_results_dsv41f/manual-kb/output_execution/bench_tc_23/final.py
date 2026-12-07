from grass.tools import Tools
tools = Tools()

tools.r_fill_dir(
    input="elevation",
    output="elevation_filled",
    direction="bench_flow_direction",
    format="grass",
)
