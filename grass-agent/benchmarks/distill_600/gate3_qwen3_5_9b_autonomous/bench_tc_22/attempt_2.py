from grass.tools import Tools
tools = Tools()

# The ROAD_NAME column contains the named road features we want to extract.
# We will use v_extract with a WHERE clause to filter roads that have non-null ROAD_NAME values.
# Pass -1 for layer to get all layers, and type="line,boundary,centroid" since roads are typically lines/centroids.

tools.v_extract(
    input="roadsmajor",
    where="ROAD_NAME IS NOT NULL",
    output="bench_named_roads",
    type="line,boundary,centroid",
    new=-1,
    overwrite=True
)
