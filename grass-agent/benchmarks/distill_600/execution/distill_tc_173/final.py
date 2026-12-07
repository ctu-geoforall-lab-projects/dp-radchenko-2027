from grass.tools import Tools
tools = Tools()

tools.g_copy(vector="streams,distill_streams_len_azimuth", overwrite=True)

tools.v_db_addcolumn(
    map="distill_streams_len_azimuth",
    columns="seg_len_m double precision,seg_azimuth double precision",
)

tools.v_to_db(
    map="distill_streams_len_azimuth",
    type="line",
    option="length",
    columns="seg_len_m",
    units="meters",
    overwrite=True,
)

tools.v_to_db(
    map="distill_streams_len_azimuth",
    type="line",
    option="azimuth",
    columns="seg_azimuth",
    units="degrees",
    overwrite=True,
)
