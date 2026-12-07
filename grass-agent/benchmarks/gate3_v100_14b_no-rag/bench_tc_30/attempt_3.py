from grass.tools import Tools
tools = Tools()

# Extract geology polygons with non-null GEO_NAME into bench_named_geology
tools.v_select(ainput="geology", binput="geonames", alayer=1, blayer=1, operator="not_equal", where="GEO_NAME IS NOT NULL", output="bench_named_geology")
