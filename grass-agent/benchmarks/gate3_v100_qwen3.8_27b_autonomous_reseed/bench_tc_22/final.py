from grass.tools import Tools
tools = Tools()

tools.v_extract(
    input="streets",
    output="bench_named_roads",
    where="STNAME IS NOT NULL AND STNAME != ''"
)
