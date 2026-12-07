from grass.tools import Tools

tools = Tools()

# Extract geology polygons with a non-null GEO_NAME attribute.
# GEO_NAME is a string column in the geology vector map, so "!=" NULL
# (which would be "is not null" for SQL) works as a direct comparison.
tools.v_extract(
    input="geology",
    type="area",
    where="GEO_NAME != ''",
    output="bench_named_geology",
)
