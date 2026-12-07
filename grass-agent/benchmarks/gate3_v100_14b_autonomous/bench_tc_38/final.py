from grass.tools import Tools
tools = Tools()

# Perform v.distance to find the nearest hospital for each school and record the distance
tools.v_distance(**{"from": "schools", "to": "hospitals", "upload": "dist", "output": "bench_schools_distance"})
