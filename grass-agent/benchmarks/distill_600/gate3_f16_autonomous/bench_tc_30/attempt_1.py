from grass.tools import Tools

tools = Tools()

# The 'geology' vector map has both "GEO_ID" and "GEO_NAME" attribute columns.
# GEO_NAME is a string (varchar) that can be NULL; we want only non-NULL values.
tools.v_extract(
    input="geology",
    type="area",
    where="GEO_NAME is not null",
    output="bench_named_geology",
)
