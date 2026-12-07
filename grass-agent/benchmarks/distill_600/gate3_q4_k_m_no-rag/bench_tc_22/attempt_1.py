from grass.tools import Tools

tools = Tools()

# The task refers to "named roads", but the available dataset only has a single
# roadsmajor vector map. We assume this is the intended target.
tools.v_extract(
    input="roadsmajor",
    type="line",
    output="bench_named_roads",
    overwrite=True,
)
