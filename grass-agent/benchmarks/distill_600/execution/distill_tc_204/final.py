from grass.tools import Tools
tools = Tools()

tools.g_copy(vector="railroads,distill_railroads_geom_stats", overwrite=True)

tools.v_db_addcolumn(
    map="distill_railroads_geom_stats",
    columns="track_len_m double precision,track_sinuosity double precision",
)

tools.v_to_db(
    map="distill_railroads_geom_stats",
    type="line",
    option="length",
    columns="track_len_m",
    units="meters",
    overwrite=True,
)

tools.v_to_db(
    map="distill_railroads_geom_stats",
    type="line",
    option="sinuous",
    columns="track_sinuosity",
    overwrite=True,
)
