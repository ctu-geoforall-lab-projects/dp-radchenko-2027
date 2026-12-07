from grass.tools import Tools
tools = Tools()

tools.g_copy(vector="railroads,distill_railroads_metrics", overwrite=True)

tools.v_db_addcolumn(
    map="distill_railroads_metrics",
    columns="len_m double precision,sinuosity double precision",
)

tools.v_to_db(
    map="distill_railroads_metrics",
    type="line",
    option="length",
    columns="len_m",
    units="meters",
    overwrite=True,
)

tools.v_to_db(
    map="distill_railroads_metrics",
    type="line",
    option="sinuous",
    columns="sinuosity",
    overwrite=True,
)
