from grass.tools import Tools
tools = Tools()

# Step 1: Extract non-null GEO_NAME polygons from the geology vector map
tools.v_extract(
    input="geology",
    type="area",
    where="GEO_NAME IS NOT NULL",
    output="bench_named_geology"
)
