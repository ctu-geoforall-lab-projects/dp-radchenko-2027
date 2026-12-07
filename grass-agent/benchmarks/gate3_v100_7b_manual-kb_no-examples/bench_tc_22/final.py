from grass.tools import Tools
tools = Tools()

# Extract named road features from the road network into bench_named_roads
tools.v_extract(input="roadsmajor", type="line", cats="12345", output="bench_named_roads")
