from grass.tools import Tools
tools = Tools()

# Extract geology polygons that have a non-null GEO_NAME into bench_named_geology
tools.v_extract(input="geology", output="bench_named_geology", type="area", where="GEO_NAME IS NOT NULL")
