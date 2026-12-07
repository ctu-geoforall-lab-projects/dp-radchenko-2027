from grass.tools import Tools
tools = Tools()

tools.v_clean(
    input="streets",
    output="bench_roads_clean",
    tool="snap,rmdupl",
    threshold="1,0",
    type="line",
)
