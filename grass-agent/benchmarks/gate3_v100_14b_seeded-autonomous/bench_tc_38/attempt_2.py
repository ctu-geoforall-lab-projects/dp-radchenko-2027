from grass.tools import Tools
tools = Tools()

# Add a new column 'dist' to the 'schools' vector map
tools.v_db_addcolumn(map="schools", columns="dist double precision")

# Find the nearest hospital for each school and record the distance in the 'dist' column
tools.v_distance(**{"from": "schools", "to": "hospitals", "upload": "dist", "column": "dist"})
