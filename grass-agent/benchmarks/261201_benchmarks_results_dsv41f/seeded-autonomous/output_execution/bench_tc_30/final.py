from grass.tools import Tools
tools = Tools()

# Extract geology polygons whose GEO_NAME attribute is not NULL.
# geology is an area vector map (boundaries + centroids); select type=area.
tools.v_extract(
    input="geology",
    output="bench_named_geology",
    type="area",
    where="GEO_NAME IS NOT NULL",
    overwrite=True,
)
