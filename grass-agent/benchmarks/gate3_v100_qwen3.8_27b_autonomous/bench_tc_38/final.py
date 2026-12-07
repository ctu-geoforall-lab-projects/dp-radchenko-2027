from grass.tools import Tools
tools = Tools()

# Copy schools to the output map
tools.g_copy(vector="schools,bench_schools_distance")

# Add the 'dist' column to the copied map (must exist before v.distance upload)
tools.v_db_addcolumn(map="bench_schools_distance", columns="dist DOUBLE PRECISION")

# Find nearest hospital for each school and upload distance into 'dist' column
tools.v_distance(**{"from": "bench_schools_distance", "to": "hospitals", "upload": "dist", "column": "dist", "from_type": "point", "to_type": "point"})
