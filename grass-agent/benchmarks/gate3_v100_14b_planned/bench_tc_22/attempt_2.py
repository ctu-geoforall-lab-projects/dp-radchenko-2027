from grass.tools import Tools
tools = Tools()

# Step 1: Extract named road features
tools.v_extract(input="streets", where="NAME != ''", output="named_roads")

# Step 2: Clip named roads to the region boundary
tools.v_clip(input="named_roads", clip="boundary_region", output="bench_named_roads")
