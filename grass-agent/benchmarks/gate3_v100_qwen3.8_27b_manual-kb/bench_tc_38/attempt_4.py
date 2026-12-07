from grass.tools import Tools
tools = Tools()

tools.v_db_addcolumn(table="schools", options="dist double precision")
tools.v_distance(**{"from": "schools", "to": "hospitals", "upload": "dist", "column": "dist", "output": "bench_schools_distance"})
