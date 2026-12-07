from grass.tools import Tools
tools = Tools()

# Inspecting roadsmajor vector map
# Geometry type: line
# Columns: cat, name, osm_id, type, oneway, bridge, tunnel, surface, maxspeed, lanes, lit, layer

# Using v.extract to extract named road features
tools.v_extract(input="roadsmajor", type="line", where="name != ''", output="bench_named_roads")
