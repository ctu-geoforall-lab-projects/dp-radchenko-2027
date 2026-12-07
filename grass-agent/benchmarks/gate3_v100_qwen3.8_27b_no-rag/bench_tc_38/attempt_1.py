from grass.tools import Tools
tools = Tools()

# Copy schools to the output vector
tools.v_extract(input="schools", output="bench_schools_distance")

# Find nearest hospital for each school, record distance in column "dist"
tools.v_distance(**{"from": "bench_schools_distance", "to": "hospitals", "upload": "dist", "column": "dist"})
