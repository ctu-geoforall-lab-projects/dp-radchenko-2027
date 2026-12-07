from grass.tools import Tools
tools = Tools()

# Inspect the geology vector map to confirm GEO_NAME column exists and its SQL type
tools.describe_vector(map_name="geology")

# Extract area features (polygons) where GEO_NAME is non-null using v.extract with WHERE condition
output = "bench_named_geology"
input_map = "geology"

tools.v_extract(input=input_map, output=output, type=["area"], where="GEO_NAME IS NOT NULL")
