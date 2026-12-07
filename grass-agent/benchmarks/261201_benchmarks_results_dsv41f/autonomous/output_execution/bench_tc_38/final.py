from grass.tools import Tools
tools = Tools()

tools.g_copy(vector="schools,bench_schools_distance")
tools.v_db_addcolumn(map="bench_schools_distance", columns="dist double precision")
tools.v_distance(
    **{"from": "bench_schools_distance"},
    to="hospitals",
    from_type="point",
    to_type="point",
    upload="dist",
    column="dist",
)
