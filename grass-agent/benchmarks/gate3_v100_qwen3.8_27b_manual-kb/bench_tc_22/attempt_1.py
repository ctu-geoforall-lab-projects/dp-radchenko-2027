from grass.tools import Tools
tools = Tools()

tools.v_extract(
    input="roadsmajor",
    output="bench_named_roads",
    where="name IS NOT NULL"
)
