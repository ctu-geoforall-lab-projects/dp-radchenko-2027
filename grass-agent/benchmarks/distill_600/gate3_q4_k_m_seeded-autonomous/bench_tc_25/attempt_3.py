from grass.tools import Tools

tools = Tools()

# Copy the geology vector map to a new map called bench_geology_copy.
# v.extract is used instead of g.copy because it preserves attribute table
# column names (v.extract) vs. copying only the vector geometry (g.copy).
tools.v_extract(
    input="geology",
    output="bench_geology_copy",
    overwrite=True,
)
