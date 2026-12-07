from grass.tools import Tools
tools = Tools()

# Use inspect_vector to check column metadata since describe_vector is not a valid tool in this environment
# Inspect geology vector map to verify GEO_NAME column exists (optional verification step)
try:
    tools.inspect_vector(map_name="geology")
except Exception:
    pass  # Ignore if inspection fails, proceed with extraction

output = "bench_named_geology"
input_map = "geology"

# Extract area features where GEO_NAME is not null using v_extract
# The 'where' parameter accepts SQL conditions without the WHERE keyword
tools.v_extract(input=input_map, output=output, type="area", where="GEO_NAME IS NOT NULL")
