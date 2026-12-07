from grass.tools import Tools
tools = Tools()
tools.v_extract(
    input="geology",
    output="bench_named_geology",
    where="GEO_NAME IS NOT NULL",
    type="area",
)
