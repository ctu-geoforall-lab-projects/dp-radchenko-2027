from grass.tools import Tools
tools = Tools()

# Extract geology polygons with non-null GEO_NAME
tools.v_extract(
    input="geology",
    where="GEO_NAME IS NOT NULL",
    output="bench_named_geology",
    type="area"
)
