from grass.tools import Tools
tools = Tools()

# Find the nearest hospital for each school and record the distance in a column named dist
tools.v_distance(**{"from": "schools", "to": "firestations", "upload": "dist", "output": "bench_schools_distance", "column": "dist"})
