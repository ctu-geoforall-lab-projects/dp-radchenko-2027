from grass.tools import Tools

tools = Tools()

# Extract named road features from the road network into bench_named_roads
tools.v_extract(
    input="roadsmajor",
    output="bench_named_roads",
    where='ROAD_NAME IS NOT NULL AND ROAD_NAME != ""'
)
