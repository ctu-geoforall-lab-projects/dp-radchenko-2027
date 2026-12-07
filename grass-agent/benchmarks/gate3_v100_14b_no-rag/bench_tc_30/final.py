from grass.tools import Tools
tools = Tools()

# Extract geology polygons with non-null GEO_NAME into bench_named_geology
tools.v_select(a="geology", b="geonames", columns="cat", operator="not_equal", where="GEO_NAME IS NOT NULL", output="bench_named_geology")
