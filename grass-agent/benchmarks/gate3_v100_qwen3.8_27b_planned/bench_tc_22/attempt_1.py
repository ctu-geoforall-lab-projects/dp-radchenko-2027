from grass.tools import Tools
tools = Tools()

tools.v_extract(
    input="roadsmajor",
    where="name IS NOT NULL AND name != ''",
    output="bench_named_roads"
)
