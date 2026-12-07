from grass.tools import Tools

tools = Tools()

# Extract geology polygons that have a non-null GEO_NAME attribute.
# v.extract with the -t flag (do not copy attributes) ensures that only
# the geometries are transferred, keeping the original category values.
tools.v_extract(
    input="geology",
    output="bench_named_geology",
    type="area",
    where="GEO_NAME is not null",
    flags="t",
)
