from grass.tools import Tools
tools = Tools()

# Step 1: Copy schools to the output name
tools.g_copy(vector="schools,bench_schools_distance")

# Step 2: Add the dist column (must exist before v.distance upload)
tools.v_db_addcolumn(map="bench_schools_distance", columns="dist double precision")

# Step 3: Find nearest hospital for each school and upload distance
tools.v_distance(**{"from": "bench_schools_distance"}, to="hospitals", upload="dist", column="dist")
