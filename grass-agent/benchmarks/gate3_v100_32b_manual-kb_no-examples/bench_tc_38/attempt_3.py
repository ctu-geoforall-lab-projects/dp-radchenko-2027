from grass.tools import Tools
tools = Tools()
tools.v_db_addcolumn(map="schools", columns="dist DOUBLE PRECISION", quiet=True)
tools.v_distance(**{"from": "schools", "to": "hospitals", "upload": "dist", "overwrite": True})
