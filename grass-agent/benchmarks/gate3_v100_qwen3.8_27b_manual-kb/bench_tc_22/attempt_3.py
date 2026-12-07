from grass.tools import Tools
tools = Tools()

tools.v_extract(
    input="roadsmajor",
    output="bench_named_roads",
    type="line"
)
