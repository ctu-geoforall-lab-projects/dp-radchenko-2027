from grass.tools import Tools
tools = Tools()

tools.g_copy(vector="roadsmajor,distill_roadsmajor_metrics", overwrite=True)

tools.v_db_addcolumn(
    map="distill_roadsmajor_metrics",
    columns="length_m double precision,sinuosity_val double precision",
)

tools.v_to_db(
    map="distill_roadsmajor_metrics",
    type="line",
    option="length",
    columns="length_m",
    units="meters",
    overwrite=True,
)

tools.v_to_db(
    map="distill_roadsmajor_metrics",
    type="line",
    option="sinuous",
    columns="sinuosity_val",
    overwrite=True,
)
