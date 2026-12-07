from grass.tools import Tools

tools = Tools()

tools.g_copy(vector="firestations,distill_firestations_rail_proximity")

tools.v_db_addcolumn(
    map="distill_firestations_rail_proximity",
    columns="rail_dist_m double precision",
)

tools.v_distance(
    **{
        "from": "distill_firestations_rail_proximity",
        "from_type": "point",
        "to": "railroads",
        "to_type": "line",
        "upload": "dist",
        "column": "rail_dist_m",
    }
)
