from grass.tools import Tools
tools = Tools()

# Copy schools to the output vector
tools.v_extract(input="schools", output="bench_schools_distance")

# Add the "dist" column to the attribute table before writing distances
tools.v_db_addcolumn(table="bench_schools_distance", columns="dist double precision")

# Find nearest hospital for each school, record distance in column "dist"
tools.v_distance(**{"from": "bench_schools_distance", "to": "hospitals", "upload": "dist", "column": "dist"})
