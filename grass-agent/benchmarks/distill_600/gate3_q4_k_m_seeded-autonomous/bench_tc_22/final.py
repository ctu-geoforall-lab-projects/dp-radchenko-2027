from grass.tools import Tools
tools = Tools()

# The task requires extracting "named" roads from the major road network.
# The roadsmajor map has a "ROAD_NAME" attribute column that stores the name of each road.
# v.extract with type="line" and cats=* (all categories) will copy all named roads into the new output map.
tools.v_extract(
    input="roadsmajor",
    layer="1",
    type="line",
    where="ROAD_NAME is not null",
    output="bench_named_roads",
    overwrite=True,
)
