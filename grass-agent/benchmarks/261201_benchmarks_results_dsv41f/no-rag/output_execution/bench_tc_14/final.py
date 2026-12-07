from grass.tools import Tools
tools = Tools()

# Clean the major roads network: remove duplicate line segments and snap nodes with 1-meter threshold
tools.v_clean(
    input="roadsmajor",
    output="bench_roads_clean",
    tool="rmdupl,snap",
    threshold="1,1",
)
