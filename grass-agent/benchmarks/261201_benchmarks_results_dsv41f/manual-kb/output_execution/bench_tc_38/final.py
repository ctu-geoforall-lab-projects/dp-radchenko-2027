from grass.tools import Tools
tools = Tools()

# Copy schools to a new vector map so we don't alter the original table
tools.g_copy(vector="schools,bench_schools_distance")

# Add the distance column
tools.v_db_addcolumn(
    map="bench_schools_distance",
    columns="dist double precision",
)

# Find the nearest hospital for each school and upload the distance
tools.v_distance(
    **{"from": "bench_schools_distance"},
    to="hospitals",
    upload="dist",
    column="dist",
)
