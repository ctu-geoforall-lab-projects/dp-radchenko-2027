from grass.tools import Tools
tools = Tools()

import grass.script

# Find the nearest hospital for each school and record the distance in a column named dist
tools.v_distance(
    **{"from": "schools", "to": "hospitals", "upload": "dist", "column": "dist", "output": "bench_schools_distance"}
)
