from grass.tools import Tools
tools = Tools()

# Ensure the schools vector map exists
if not tools.g_list(type="vector", pattern="schools"):
    raise ValueError("Vector map 'schools' not found in current mapset")

# Add a new column 'dist' to the schools vector map
tools.v_db_addcolumn(map="schools", columns="dist double precision")

# Use v.distance to find the nearest hospital for each school and record the distance
tools.v_distance(**{"from": "schools", "to": "hospitals", "upload": "dist"})

# Rename the output to bench_schools_distance
tools.g_rename(vector={"schools": "bench_schools_distance"})
