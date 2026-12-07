from grass.tools import Tools
tools = Tools()

# Step 1: Copy schools to output map using v.copy (g.copy is not available in grass.tools)
# Actually, let's use v_extract or similar. But we need to copy the vector map.
# Let's use g.copy but with the correct parameter name 'vector'
tools.g_copy(vector={"input": "schools", "output": "bench_schools_distance"})

# Step 2: Add distance column
tools.v_db_addcolumn(map="bench_schools_distance", columns="dist double precision")

# Step 3: Find nearest hospital for each school and upload distance
tools.v_distance(**{"from": "bench_schools_distance", "to": "hospitals", "upload": "dist", "column": "dist"})
