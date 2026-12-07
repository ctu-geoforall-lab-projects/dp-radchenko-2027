from grass.tools import Tools
tools = Tools()

tools.g_copy(vector="railroads,distill_railroads_azimuth_len", overwrite=True)

tools.v_db_addcolumn(
    map="distill_railroads_azimuth_len",
    columns="line_azim double precision,len_meters double precision",
)

tools.v_to_db(
    map="distill_railroads_azimuth_len",
    type="line",
    option="azimuth",
    columns="line_azim",
    units="degrees",
    overwrite=True,
)

tools.v_to_db(
    map="distill_railroads_azimuth_len",
    type="line",
    option="length",
    columns="len_meters",
    units="meters",
    overwrite=True,
)
