from grass.modules import v_select, vector_copy
tools = Tools()

# Use v_select with a NULL map as source to select all features from geology@PERMANENT
tools.v_select(
    input="geology@PERMANENT",
    output="bench_geology_copy",
    where="1=1"
)
