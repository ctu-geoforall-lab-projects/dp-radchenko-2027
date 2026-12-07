from grass.tools import Tools

tools = Tools()

# Schools (points) are the "from" locations; hospitals (points) are the "to"
# locations. v.distance uploads the straight-line Euclidean distance into a new
# column 'dist' of the school point attribute table.
tools.v_distance(
    **{
        "from": "schools",
        "to": "hospitals",
        "upload": ["dist"],
        "output": "bench_schools_distance",
    }
)
