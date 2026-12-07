from grass.tools import Tools
tools = Tools()

# Compute nearest hospital for each school and upload the distance into the "dist" column.
# "schools" and "hospitals" are both available vector maps in this dataset.
# v.distance will create the new "dist" column automatically.
tools.v_distance(
    **{
        "from": "schools",
        "to": "hospitals",
        "upload": "dist",
        "column": "dist",
        "output": "bench_schools_distance",
    }
)
