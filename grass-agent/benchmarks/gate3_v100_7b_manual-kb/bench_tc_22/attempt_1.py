from grass.tools import Tools
tools = Tools()

# Extract the named road features from the road network into bench_named_roads
tools.v_extract(input="roadsmajor", layer="1", type="line", cats="100,200,300", output="bench_named_roads")
