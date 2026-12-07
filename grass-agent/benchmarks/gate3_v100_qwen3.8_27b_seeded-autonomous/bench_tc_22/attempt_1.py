from grass.tools import Tools
tools = Tools()

# Extract named road features (roads with a non-null, non-empty ROAD_NAME) from the road network
tools.v_extract(
    input="roadsmajor",
    output="bench_named_roads",
    where="ROAD_NAME IS NOT NULL AND ROAD_NAME != ''",
    type="line"
)
