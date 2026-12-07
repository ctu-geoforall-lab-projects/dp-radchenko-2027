from grass.tools import Tools
tools = Tools()

# Add a column 'dist' to the schools vector map to store the distance to the nearest hospital
tools.v_db_addcolumn(map="schools", columns="dist double precision")

# Use v.distance to find the nearest hospital for each school and upload the distance to the 'dist' column
tools.v_distance(**{"from": "schools", "to": "hospitals", "upload": "dist", "column": "dist"})
