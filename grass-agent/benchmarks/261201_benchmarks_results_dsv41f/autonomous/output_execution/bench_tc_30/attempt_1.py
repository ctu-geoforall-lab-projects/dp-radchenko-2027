from grass.tools import Tools

tools = Tools()

# Extract geology polygons whose GEO_NAME attribute is not NULL.
# Input vector map: geology@PERMANENT (column GEO_NAME is CHARACTER).
tools.v_extract(
    input="geology",
    type="area",
    where="GEO_NAME IS NOT NULL",
    output="bench_named_geology",
)
