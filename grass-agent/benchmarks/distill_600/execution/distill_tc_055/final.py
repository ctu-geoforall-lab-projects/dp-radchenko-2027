from grass.tools import Tools
tools = Tools()

tools.g_copy(vector="schools,distill_schools_coords", overwrite=True)

try:
    tools.v_db_addcolumn(
        map="distill_schools_coords",
        columns="easting_m double precision,northing_m double precision",
    )
except Exception:
    pass

tools.v_to_db(
    map="distill_schools_coords",
    option="coor",
    columns="easting_m,northing_m",
    overwrite=True,
)
