from grass.tools import Tools

tools = Tools()

# Extract named road features (categories from the geonames attribute table)
# from the major road network into a new vector map.
tools.v_extract(
    input="roadsmajor",
    layer="1",
    type="line",
    cats="@geonames",
    output="bench_named_roads",
    overwrite=True,
)
