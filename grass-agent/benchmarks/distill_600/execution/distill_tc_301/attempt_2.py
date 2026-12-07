from grass.tools import Tools
tools = Tools()

tools.g_copy(vector="roadsmajor,distill_roadsmajor_sinuosity", overwrite=True)
tools.v_db_addcolumn(
    map="distill_roadsmajor_sinuosity",
    columns="sinuosity_val double precision",
)
tools.v_to_db(
    map="distill_roadsmajor_sinuosity",
    type="line",
    option="sinuous",
    columns="sinuosity_val",
    overwrite=True,
)
