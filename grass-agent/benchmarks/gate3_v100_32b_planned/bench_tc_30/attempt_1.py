from grass.tools import Tools
tools = Tools()

# Step 1: Extract geology polygons with non-null GEO_NAME
tools.v_extract(input="geology", type="area", where="GEO_NAME IS NOT NULL", output="geology_non_null")

# Step 2: Rename geology_non_null to bench_named_geology
tools.v_extract(input="geology_non_null", type="area", output="bench_named_geology")
