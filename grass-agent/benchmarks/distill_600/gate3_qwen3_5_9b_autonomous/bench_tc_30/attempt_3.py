from grass.tools import Tools
tools = Tools()

# Skip inspection tools that are not available in this environment and proceed directly to extraction.
output = "bench_named_geology"
input_map = "geology"

# Extract area features where GEO_NAME is not null using v_extract
tools.v_extract(input=input_map, output=output, type="area", where="GEO_NAME IS NOT NULL")
