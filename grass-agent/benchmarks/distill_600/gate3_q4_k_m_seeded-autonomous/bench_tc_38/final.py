from grass.tools import Tools

tools = Tools()

# Add the 'dist' column to the schools attribute table
tools.v_db_addcolumn(
    map="schools",
    columns="dist double precision",
)

# Find the nearest hospital for each school and upload the distance to the new 'dist' column
tools.v_distance(
    from="schools",
    to="hospitals",
    upload="dist",
    column="dist",
    output="bench_schools_distance",
)
