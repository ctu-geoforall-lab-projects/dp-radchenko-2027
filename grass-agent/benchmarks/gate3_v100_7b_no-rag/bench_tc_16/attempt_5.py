from grass.tools import Tools
tools = Tools()

# Compute least-cost surface
tools.v_distance(**{"from": "points_of_interest", "to": "elevation", "output": "bench_cost_surface", "upload": "cat", "column": "cat"})
