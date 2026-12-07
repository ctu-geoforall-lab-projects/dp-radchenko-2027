from grass.tools import Tools
tools = Tools()

tools.g_copy(vector="hospitals,distill_hospitals_to_streams")
tools.g_copy(vector="streams,distill_streams_with_sinuosity")

try:
    tools.v_db_addcolumn(
        map="distill_streams_with_sinuosity",
        columns="sinuosity double precision",
    )
except Exception:
    pass

tools.v_to_db(
    map="distill_streams_with_sinuosity",
    option="sinuous",
    columns="sinuosity",
)

try:
    tools.v_db_addcolumn(
        map="distill_hospitals_to_streams",
        columns="nearest_cat integer",
    )
except Exception:
    pass

try:
    tools.v_db_addcolumn(
        map="distill_hospitals_to_streams",
        columns="dist_m double precision",
    )
except Exception:
    pass

tools.v_distance(
    **{
        "from": "distill_hospitals_to_streams",
        "to": "distill_streams_with_sinuosity",
        "upload": ["cat", "dist"],
        "column": ["nearest_cat", "dist_m"],
    }
)
