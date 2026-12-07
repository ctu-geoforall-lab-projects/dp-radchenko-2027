from grass.tools import Tools
tools = Tools()

# Use the major roads network, which carries road names
# (roadsmajor is the closest listed map to "the road network")
tools.v_extract(
    input="roadsmajor",
    output="bench_named_roads",
    where="NAME IS NOT NULL AND NAME <> ''",
    type="line,boundary",
)

# Report the extracted result
tools.v_info(map="bench_named_roads")
