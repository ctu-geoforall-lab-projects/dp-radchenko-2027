from grass.tools import Tools
tools = Tools()

# Inspect the geology vector map
tools.describe_vector(map_name="geology")

# Copy the geology vector to the new vector map bench_geology_copy
tools.v_copy(input="geology", output="bench_geology_copy")
