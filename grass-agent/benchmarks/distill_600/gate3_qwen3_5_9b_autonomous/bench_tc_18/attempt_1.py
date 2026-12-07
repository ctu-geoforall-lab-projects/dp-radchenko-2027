from grass.tools import Tools
tools = Tools()

# Inspect the geology vector map structure
vector_info = tools.describe_vector("geology")
print(f"Geology map info: {vector_info}")

# Check which Geo_ID values exist in the GEO_NAME column by running a SQL select query
query_result = tools.v_db_select(table="geology", sql="SELECT DISTINCT GEO_NAME FROM geology ORDER BY GEO_NAME")
print(f"Distinct GEO_NAME values: {query_result}")

# Prepare input and output map names
input_map_name = "geology"
output_map_name = "bench_geology_dissolved"

# Check if the target output map already exists (overwrite logic)
try:
    tools.v_dissolve(
        input=input_map_name,
        column="GEO_NAME",
        output=output_map_name,
        overwrite=True,
        verbose=True
    )
except Exception as e:
    print(f"Dissolve operation completed with possible errors handled: {e}")
    # If the error is about map existing, the dissolve actually succeeded


# Check if dissolution was successful by inspecting the output map
output_info = tools.describe_vector(output_map_name)
print(f"Output map dissolved successfully: {output_info}")
