from grass.tools import Tools
tools = Tools()

# Extract the named road features from the road network into bench_named_roads
tools.v_extract(
    input="roadsmajor",
    type="line",
    where="ROAD_NAME = 'Bench'",
    output="bench_named_roads"
)
