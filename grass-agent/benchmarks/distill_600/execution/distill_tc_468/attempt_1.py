from grass.tools import Tools
tools = Tools()

tools.g_copy(vector="hospitals,distill_hospitals_to_fire_dist")

tools.v_db_addcolumn(map="distill_hospitals_to_fire_dist", columns="fire_dist_m double precision")

tools.v_distance(**{"from": "distill_hospitals_to_fire_dist", "to": "firestations", "upload": "dist", "column": "fire_dist_m"})
