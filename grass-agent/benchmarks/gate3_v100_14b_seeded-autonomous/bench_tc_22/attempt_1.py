from grass.tools import Tools
tools = Tools()

# Extract named road features from the road network into bench_named_roads
tools.v_extract(input="roadsmajor", where="ROAD_NAME = 'Main St' OR ROAD_NAME = 'Second St'", output="bench_named_roads")
