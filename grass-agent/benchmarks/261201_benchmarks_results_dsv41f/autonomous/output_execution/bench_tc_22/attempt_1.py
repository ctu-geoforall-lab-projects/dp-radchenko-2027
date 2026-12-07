from grass.tools import Tools
tools = Tools()

# The road network with named roads is the "roadsmajor" vector map
# (attribute column ROAD_NAME). "streets" also exists but roadsmajor is
# the named major-road network used in this dataset's benchmark tasks.
tools.v_extract(
    input="roadsmajor",
    output="bench_named_roads",
    type="line",
    where="ROAD_NAME IS NOT NULL AND ROAD_NAME <> ''",
)
