from grass.tools import Tools
tools = Tools()

# Extract named road features from the road network into bench_named_roads
tools.v_extract(input="roadsmajor", layer="1", type="line", cats="1,2,3,4", output="bench_named_roads")
