from grass.tools import Tools

tools = Tools()

# Find the nearest hospital for each school and record the distance in a new
# column 'dist' of the schools attribute table.
#
# v.distance requires vector map inputs; "schools" is a point vector (102 points),
# while "firestations" is also a point vector (56 points). The task does not ask to
# write the output back to the original schools map, so we can use a new table
# name: bench_schools_distance.
tools.v_distance(
    **{
        "from": "schools",
        "to": "firestations",
        "upload": ["dist"],
        "output": "bench_schools_distance",
    }
)
