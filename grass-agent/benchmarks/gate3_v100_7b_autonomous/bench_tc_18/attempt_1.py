from grass.tools import Tools
tools = Tools()

# Inspect the geology vector map to understand its structure
tools.describe_vector(map_name="geology")

# Dissolve adjacent geology polygons that share the same GEO_NAME attribute
tools.v_dissolve(input="geology", column="GEO_NAME", output="bench_geology_dissolved")
