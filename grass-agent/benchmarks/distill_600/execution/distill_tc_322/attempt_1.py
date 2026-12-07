from grass.tools import Tools
tools = Tools()

tools.g_copy(vector="firestations,distill_firestations_nearest_stream")

tools.v_db_addcolumn(
    map="distill_firestations_nearest_stream",
    columns="dist_stream_m double precision",
)

tools.v_distance(
    **{"from": "distill_firestations_nearest_stream"},
    from_type="point",
    to="streams",
    to_type="line",
    upload="dist",
    column="dist_stream_m",
    output="distill_fire_to_stream_links",
)
