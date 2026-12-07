from grass.tools import Tools
tools = Tools()

# Extract only features with a non-empty road name from the street network
# (WHERE clause applied to the name attribute column of the 'streets' map)
tools.v_extract(
    input="streets",
    output="bench_named_roads",
    type="line",
    where="NAME IS NOT NULL",
)
