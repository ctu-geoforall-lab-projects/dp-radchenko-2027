from grass.tools import Tools
tools = Tools()

tools.v_extract(
    input="geology",
    type="area",
    where="GEO_NAME IS NOT NULL",
    output="bench_named_geology",
)
