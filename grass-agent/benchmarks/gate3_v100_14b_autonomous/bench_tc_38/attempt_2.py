from grass.tools import Tools
tools = Tools()

# Add a new column 'dist' to the schools vector map
tools.v_db_addcolumn(map="schools", column="dist double precision")

# Perform v.distance to find the nearest hospital for each school and record the distance
tools.v_distance(**{"from": "schools", "to": "hospitals", "upload": "dist", "column": "dist", "output": "bench_schools_distance"})
