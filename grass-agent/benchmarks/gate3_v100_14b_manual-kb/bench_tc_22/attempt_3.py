from grass.tools import Tools
tools = Tools()

# Extract named road features from the road network
tools.v_extract(
    input="roadsmajor",
    output="bench_named_roads",
    where="name = 'Main Street' OR name = 'Park Avenue'",
    type="line"  # Ensure we are extracting line features
)
