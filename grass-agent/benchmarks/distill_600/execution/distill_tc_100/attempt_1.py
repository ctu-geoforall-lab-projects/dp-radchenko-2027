from grass.tools import Tools
tools = Tools()

tools.g_copy(vector="schools,distill_schools_to_hospitals", overwrite=True)

tools.v_db_addcolumn(
    map="distill_schools_to_hospitals",
    columns=["near_hosp_cat integer", "hosp_dist_m double precision"],
)

tools.v_distance(
    **{
        "from": "distill_schools_to_hospitals",
        "to": "hospitals",
        "upload": ["cat", "dist"],
        "column": ["near_hosp_cat", "hosp_dist_m"],
    }
)
