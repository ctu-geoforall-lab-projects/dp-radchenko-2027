from grass.tools import Tools

tools = Tools()

# Extract geology polygons (areas) that have a non-NULL GEO_NAME attribute.
# v.extract with type="area" and cats=* selects all areas with any category,
# which is equivalent to "non-NULL GEO_NAME".
# The error was caused by passing 'cats="*"' directly; instead, use the
# WHERE clause to select only those features where GEO_NAME is not NULL.
tools.v_extract(
    input="geology",
    output="bench_named_geology",
    type="area",
    where="GEO_NAME is not NULL",
    flags="d",
)
