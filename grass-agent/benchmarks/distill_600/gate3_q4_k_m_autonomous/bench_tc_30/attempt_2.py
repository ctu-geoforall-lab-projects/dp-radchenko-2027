from grass.tools import Tools

tools = Tools()

# The 'geology' vector map has both "GEO_ID" and "GEO_NAME" attribute columns.
# GEO_NAME is a string (SQL type VARCHAR) that can be NULL or an empty string.
# v.extract with type="area" and where="GEO_NAME != ''" transfers polygons
# where the GEO_NAME field is non-null (not NULL and not empty).
tools.v_extract(
    input="geology",
    output="bench_named_geology",
    type="area",
    where="GEO_NAME != ''",
)
