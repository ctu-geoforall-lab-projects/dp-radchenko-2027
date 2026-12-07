from grass.tools import Tools

tools = Tools()

# Find the nearest hospital for each school and record the distance in a new
# column 'dist' of the schools attribute table.
#
# v.distance requires vector map names as plain strings (no "map=" prefix),
# so census is used instead of the available boundary_census layer.
tools.v_distance(
    **{
        "from": "schools",
        "to": "hospitals",
        "upload": "dist",
        "column": "dist",
        "output": "bench_schools_distance",
    }
)
