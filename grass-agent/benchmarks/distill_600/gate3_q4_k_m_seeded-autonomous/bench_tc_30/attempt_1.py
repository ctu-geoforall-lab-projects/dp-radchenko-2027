from grass.tools import Tools
tools = Tools()

# Extract geology polygons (areas) that have a non-NULL GEO_NAME attribute value.
# The "GEO_NAME" column is CHARACTER (string), so it can be directly tested for NULL.
tools.v_extract(
    input="geology",
    type="area",
    where="GEO_NAME IS NOT NULL",
    output="bench_named_geology",
)
