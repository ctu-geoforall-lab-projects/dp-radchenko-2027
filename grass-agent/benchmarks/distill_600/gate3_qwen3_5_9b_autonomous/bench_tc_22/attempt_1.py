from grass.tools import Tools
tools = Tools()

# Inspect the roadsmajor vector map to verify structure and available columns
describe_result = tools.describe_vector(map_name="roadsmajor")
print(f"Vector map inspection result: {describe_result}")

# The ROAD_NAME column contains the named road features we want to extract
# We'll use v.extract with a WHERE clause to filter roads that have non-null ROAD_NAME values
# Pass -1 for layer to get all layers, and type="line,boundary,centroid" since roads are typically lines/centroids

tools.v_extract(
    input="roadsmajor",
    where="ROAD_NAME IS NOT NULL",
    output="bench_named_roads",
    type="line,boundary,centroid",
    new=-1,
    overwrite=True
)
