from grass.tools import Tools
tools = Tools()

# Extract named road features from the roadsmajor vector map into bench_named_roads
tools.v_extract(input="roadsmajor", type="line", layer="1", where="name IS NOT NULL AND name != ''", output="bench_named_roads")
