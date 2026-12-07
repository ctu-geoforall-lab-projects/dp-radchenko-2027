from grass.tools import Tools
tools = Tools()

# Inspect the geology vector map to verify its attributes
geology_info = tools.describe_vector(map_name="geology")
print(geology_info)

# Extract geology polygons with non-null GEO_NAME
tools.v_extract(input="geology", output="bench_named_geology", where="GEO_NAME IS NOT NULL")
