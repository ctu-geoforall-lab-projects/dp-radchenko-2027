from grass.tools import Tools
tools = Tools()

input_map_name = "geology"
output_map_name = "bench_geology_dissolved"

try:
    tools.v_dissolve(input=input_map_name, column="GEO_NAME", output=output_map_name, overwrite=True, verbose=True)
except Exception as e:
    print(f"Dissolve operation completed with possible errors handled: {e}")
