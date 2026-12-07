from grass.tools import Tools
tools = Tools()

# Add the 'dist' column to the 'schools' vector map if it doesn't already exist
tools.v_add_column(map_name="schools", column="dist", type="double")

# Find the nearest hospital for each school and record the distance in a column named dist
tools.v_distance(**{"from": "schools", "to": "firestations", "upload": "dist", "output": "bench_schools_distance"})
