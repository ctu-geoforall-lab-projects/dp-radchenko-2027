from grass.tools import Tools
tools = Tools()

# Dissolve adjacent geology polygons that share the same GEO_NAME attribute
tools.v_dissolve(input="geology", column="GEO_NAME", output="bench_geology_dissolved")
