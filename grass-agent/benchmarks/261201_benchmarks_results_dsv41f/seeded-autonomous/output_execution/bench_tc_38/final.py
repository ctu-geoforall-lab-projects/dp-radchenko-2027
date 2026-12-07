from grass.tools import Tools
tools = Tools()

tools.g_copy(vector="schools,bench_schools_distance", overwrite=True)
tools.v_db_addcolumn(map="bench_schools_distance", columns="dist double precision")
tools.v_distance(**{
    "from": "bench_schools_distance",
    "from_type": "point",
    "to": "hospitals",
    "to_type": "point",
    "upload": "dist",
    "column": "dist"
})
