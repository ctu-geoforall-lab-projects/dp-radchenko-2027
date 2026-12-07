from grass.tools import Tools
tools = Tools()

tools.v_db_addcolumn(map="schools", columns="dist double precision")
tools.v_distance(**{"from": "schools", "to": "hospitals", "upload": "dist", "column": "dist", "output": "bench_schools_distance"})
