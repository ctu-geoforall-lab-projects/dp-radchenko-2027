from grass.tools import Tools
tools = Tools()

tools.g_copy(vector="hospitals,distill_hospitals_to_nearest_road")

tools.v_db_addcolumn(
    map="distill_hospitals_to_nearest_road",
    columns="road_dist_m double precision",
)

tools.v_distance(
    **{
        "from": "distill_hospitals_to_nearest_road",
        "to": "roadsmajor",
        "upload": "dist",
        "column": "road_dist_m",
    }
)
