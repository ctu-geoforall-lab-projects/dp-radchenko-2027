from grass.tools import Tools
tools = Tools()

# Extract geology polygons that have a non-null GEO_NAME into bench_named_geology
tools.v_extract(input="geology", layer="1", type="area", where="GEO_NAME IS NOT NULL", output="bench_named_geology")
