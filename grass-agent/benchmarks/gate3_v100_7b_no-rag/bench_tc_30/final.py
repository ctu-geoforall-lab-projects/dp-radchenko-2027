from grass.tools import Tools
tools = Tools()

# Extract geology polygons that have a non-null GEO_NAME into bench_named_geology
tools.v_select(input="geology", where="GEO_NAME IS NOT NULL", output="bench_named_geology")
