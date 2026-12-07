from grass.tools import Tools
tools = Tools()

# Extract named road features from the road network (roadsmajor) into bench_named_roads
tools.v_extract(
    input="roadsmajor",
    output="bench_named_roads",
    where='name != ""'
)
