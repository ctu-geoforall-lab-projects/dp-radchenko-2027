from grass.tools import Tools
tools = Tools()

# Step 1: Extract named road features from the road network
tools.v_extract(input="streets", output="named_roads", where="name IS NOT NULL")

# Step 2: Clip named roads to the region boundary
tools.v_clip(input="named_roads", clip="boundary_region", output="bench_named_roads")
