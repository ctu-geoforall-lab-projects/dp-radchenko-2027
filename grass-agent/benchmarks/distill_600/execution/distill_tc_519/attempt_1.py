from grass.tools import Tools
tools = Tools()

tools.g_copy(vector="schools,distill_schools_dist_to_roads")

tools.v_db_addcolumn(
    map="distill_schools_dist_to_roads",
    columns="road_dist double precision",
)

tools.v_distance(
    **{"from": "distill_schools_dist_to_roads"},
    to="roadsmajor",
    from_type="point",
    to_type="line",
    upload="dist",
    column="road_dist",
)
